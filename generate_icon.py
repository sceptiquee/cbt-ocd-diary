# -*- coding: utf-8 -*-
"""
Генератор высококачественной антиалиасинговой иконки (app_icon.ico и app_icon_preview.png)
для приложения «Спокойный шаг — КПТ и ERP дневник при ОКР».
Не требует сторонних библиотек (использует чистую математику, SDF-сглаживание и встроенный zlib/struct).
"""

import math
import struct
import zlib


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return lo if v < lo else (hi if v > hi else v)


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = clamp((x - edge0) / (edge1 - edge0) if edge1 != edge0 else 0.0)
    return t * t * (3.0 - 2.0 * t)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def blend_rgba(dst: tuple[float, float, float, float], src: tuple[float, float, float, float]) -> tuple[float, float, float, float]:
    sr, sg, sb, sa = src
    if sa <= 0.0:
        return dst
    if sa >= 1.0:
        return (sr, sg, sb, 1.0)
    dr, dg, db, da = dst
    out_a = sa + da * (1.0 - sa)
    if out_a <= 1e-6:
        return (0.0, 0.0, 0.0, 0.0)
    out_r = (sr * sa + dr * da * (1.0 - sa)) / out_a
    out_g = (sg * sa + dg * da * (1.0 - sa)) / out_a
    out_b = (sb * sa + db * da * (1.0 - sa)) / out_a
    return (out_r, out_g, out_b, out_a)


def sd_rounded_box(px: float, py: float, bx: float, by: float, r: float) -> float:
    qx = abs(px) - bx + r
    qy = abs(py) - by + r
    return math.hypot(max(qx, 0.0), max(qy, 0.0)) + min(max(qx, qy), 0.0) - r


def sd_segment(px: float, py: float, ax: float, ay: float, bx: float, by: float) -> float:
    pax, pay = px - ax, py - ay
    bax, bay = bx - ax, by - ay
    denom = bax * bax + bay * bay
    h = clamp((pax * bax + pay * bay) / denom) if denom > 1e-8 else 0.0
    return math.hypot(pax - bax * h, pay - bay * h)


def render_icon_rgba(size: int) -> bytes:
    """
    Рендерит иконку размера size x size в формате RGBA с использованием SDF (Signed Distance Fields)
    для идеально гладких краев на любом разрешении.
    Нормализованные координаты: x, y в [-1.0, 1.0].
    """
    aa = 2.2 / size
    buf = bytearray(size * size * 4)

    # Предварительно заданный угол наклона листка (-35 градусов)
    angle = math.radians(-35.0)
    ca, sa_ang = math.cos(angle), math.sin(angle)

    for iy in range(size):
        ny = (iy + 0.5) / size * 2.0 - 1.0
        for ix in range(size):
            nx = (ix + 0.5) / size * 2.0 - 1.0

            color = (0.0, 0.0, 0.0, 0.0)

            # 1. Мягкая тень под бейджем
            d_shadow = sd_rounded_box(nx, ny - 0.03, 0.88, 0.88, 0.40)
            shadow_a = (1.0 - smoothstep(-0.02, 0.09, d_shadow)) * 0.35
            if shadow_a > 0:
                color = blend_rgba(color, (0.05, 0.12, 0.09, shadow_a))

            # 2. Основной скругленный квадрат (Squircle)
            d_bg = sd_rounded_box(nx, ny, 0.88, 0.88, 0.40)
            bg_alpha = 1.0 - smoothstep(-aa, aa, d_bg)

            if bg_alpha > 0.0:
                # Диагональный градиент фона (от глубокого лесного шалфея к мягкому изумруду)
                t_grad = clamp((nx * 0.45 + ny * 0.55 + 0.9) / 1.8)
                bg_r = lerp(0.28, 0.14, t_grad)
                bg_g = lerp(0.55, 0.30, t_grad)
                bg_b = lerp(0.42, 0.23, t_grad)

                # Теплое центральное свечение
                dist_center = math.hypot(nx * 0.9, ny + 0.05)
                glow = clamp(1.0 - dist_center / 0.85) ** 2
                bg_r = lerp(bg_r, 0.48, glow * 0.38)
                bg_g = lerp(bg_g, 0.76, glow * 0.38)
                bg_b = lerp(bg_b, 0.58, glow * 0.38)

                # Внутренняя светлая рамка
                border_mask = (1.0 - smoothstep(-aa * 2.0, 0.0, abs(d_bg + 0.022) - 0.012)) * 0.28
                bg_r = lerp(bg_r, 0.88, border_mask)
                bg_g = lerp(bg_g, 0.96, border_mask)
                bg_b = lerp(bg_b, 0.90, border_mask)

                # --- ВНУТРЕННИЕ ЭЛЕМЕНТЫ ИКОНКИ ---
                inner = (bg_r, bg_g, bg_b, 1.0)

                # 3. Спокойная бирюзовая волна («Серфинг тревоги») в нижней части
                wave_y = 0.42 + 0.08 * math.sin(nx * 3.8 + 0.4)
                d_wave = abs(ny - wave_y) - 0.075
                wave_a = (1.0 - smoothstep(-aa, aa, d_wave)) * 0.45
                if wave_a > 0:
                    inner = blend_rgba(inner, (0.52, 0.85, 0.82, wave_a))

                wave2_y = 0.56 + 0.06 * math.sin(nx * 4.2 - 1.1)
                d_wave2 = abs(ny - wave2_y) - 0.05
                wave2_a = (1.0 - smoothstep(-aa, aa, d_wave2)) * 0.30
                if wave2_a > 0:
                    inner = blend_rgba(inner, (0.68, 0.92, 0.88, wave2_a))

                # 4. Стилизованный раскрытый дневник КПТ (две мягкие страницы внизу-посередине)
                # Левая и правая страницы с легким изгибом вверх к корешку
                spine_curve = 0.06 * math.exp(-((abs(nx) / 0.28) ** 2))
                book_cy = 0.24 + spine_curve
                d_book_shadow = sd_rounded_box(nx, ny - book_cy - 0.035, 0.48, 0.22, 0.08)
                b_sh_a = (1.0 - smoothstep(-aa, aa * 3.0, d_book_shadow)) * 0.28
                if b_sh_a > 0:
                    inner = blend_rgba(inner, (0.06, 0.15, 0.11, b_sh_a))

                d_book = sd_rounded_box(nx, ny - book_cy, 0.46, 0.20, 0.07)
                book_a = 1.0 - smoothstep(-aa, aa, d_book)
                if book_a > 0:
                    # Кремово-теплый цвет страниц
                    page_shade = 1.0 - 0.12 * math.exp(-((nx / 0.07) ** 2))
                    pr = 0.97 * page_shade
                    pg = 0.95 * page_shade
                    pb = 0.89 * page_shade

                    # Тонкие строчки текста на страницах дневника
                    if abs(nx) > 0.06 and abs(nx) < 0.37:
                        for line_offset in (-0.07, 0.0, 0.07):
                            ly = book_cy + line_offset
                            if abs(ny - ly) < 0.013:
                                pr, pg, pb = 0.62, 0.74, 0.66

                    inner = blend_rgba(inner, (pr, pg, pb, book_a))

                # 5. Главный символ — Живой терапевтический листок (Символ роста и спокойствия)
                # Центр листка чуть выше дневника
                lx = nx - 0.0
                ly = ny + 0.15
                # Поворот координат для листка
                rx = lx * ca - ly * sa_ang
                ry = lx * sa_ang + ly * ca

                # Форма листка (пересечение двух дуг — vesica piscis с заостренным кончиком)
                leaf_len = 0.42
                leaf_width = 0.23
                if abs(rx) <= leaf_len + 0.08:
                    norm_x = clamp(rx / leaf_len, -1.0, 1.0)
                    profile = leaf_width * (1.0 - norm_x * norm_x) * (0.88 + 0.18 * norm_x)
                    d_leaf = abs(ry) - profile
                else:
                    d_leaf = 1.0

                # Тень от листка
                d_leaf_sh = abs(ry - 0.035) - (
                    leaf_width * max(0.0, 1.0 - clamp((rx - 0.02) / leaf_len, -1.0, 1.0) ** 2)
                )
                if abs(rx) < leaf_len:
                    l_sh_a = (1.0 - smoothstep(-aa, aa * 3.0, d_leaf_sh)) * 0.25
                    if l_sh_a > 0:
                        inner = blend_rgba(inner, (0.07, 0.18, 0.12, l_sh_a))

                leaf_a = 1.0 - smoothstep(-aa, aa, d_leaf)
                if leaf_a > 0:
                    # Градиент по листку: верхняя половина теплее и светлее, нижняя — насыщенно-мятная
                    lt = clamp((rx + leaf_len) / (2.0 * leaf_len))
                    if ry < 0:
                        lr = lerp(0.58, 0.85, lt)
                        lg = lerp(0.86, 0.96, lt)
                        lb = lerp(0.55, 0.70, lt)
                    else:
                        lr = lerp(0.42, 0.70, lt)
                        lg = lerp(0.76, 0.90, lt)
                        lb = lerp(0.48, 0.62, lt)

                    inner = blend_rgba(inner, (lr, lg, lb, leaf_a))

                # Прожилка и черешок листка
                d_stem = sd_segment(rx, ry, -leaf_len - 0.09, 0.0, leaf_len * 0.78, 0.0) - 0.018
                stem_a = 1.0 - smoothstep(-aa, aa, d_stem)
                if stem_a > 0:
                    inner = blend_rgba(inner, (0.96, 0.98, 0.92, stem_a * 0.92))

                # Боковые прожилки
                for vx in (-0.14, 0.04, 0.20):
                    d_v1 = sd_segment(rx, ry, vx, 0.0, vx + 0.09, -0.09) - 0.011
                    d_v2 = sd_segment(rx, ry, vx, 0.0, vx + 0.09, 0.09) - 0.011
                    va = max(1.0 - smoothstep(-aa, aa, d_v1), 1.0 - smoothstep(-aa, aa, d_v2))
                    if va > 0 and leaf_a > 0.5:
                        inner = blend_rgba(inner, (0.96, 0.98, 0.92, va * 0.75))

                color = blend_rgba(color, (inner[0], inner[1], inner[2], bg_alpha))

            idx = (iy * size + ix) * 4
            buf[idx] = int(clamp(color[0]) * 255 + 0.5)
            buf[idx + 1] = int(clamp(color[1]) * 255 + 0.5)
            buf[idx + 2] = int(clamp(color[2]) * 255 + 0.5)
            buf[idx + 3] = int(clamp(color[3]) * 255 + 0.5)

    return bytes(buf)


def encode_png(width: int, height: int, rgba_bytes: bytes) -> bytes:
    """Кодирует RGBA буфер в стандартный PNG файл."""
    raw_rows = bytearray()
    stride = width * 4
    for y in range(height):
        raw_rows.append(0)  # Filter type 0 (None)
        raw_rows.extend(rgba_bytes[y * stride : (y + 1) * stride])

    def make_chunk(chunk_type: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    compressed = zlib.compress(bytes(raw_rows), level=9)

    return (
        b"\x89PNG\r\n\x1a\n"
        + make_chunk(b"IHDR", ihdr)
        + make_chunk(b"IDAT", compressed)
        + make_chunk(b"IEND", b"")
    )


def save_multi_size_ico(filename: str, sizes: list[int]) -> None:
    """Создает стандартный мультиразмерный Windows .ICO файл с PNG-слоями внутри."""
    png_payloads = []
    for s in sizes:
        rgba = render_icon_rgba(s)
        png_data = encode_png(s, s, rgba)
        png_payloads.append((s, png_data))

    # Заголовок ICO: Reserved (2 bytes) = 0, Type (2 bytes) = 1 (ICO), Count (2 bytes)
    header = struct.pack("<HHH", 0, 1, len(png_payloads))
    offset = 6 + 16 * len(png_payloads)
    directory = bytearray()
    body = bytearray()

    for s, png_data in png_payloads:
        w_byte = 0 if s >= 256 else s
        h_byte = 0 if s >= 256 else s
        entry = struct.pack(
            "<BBBBHHII",
            w_byte,
            h_byte,
            0,  # Palette count
            0,  # Reserved
            1,  # Color planes
            32,  # Bits per pixel
            len(png_data),
            offset,
        )
        directory.extend(entry)
        body.extend(png_data)
        offset += len(png_data)

    with open(filename, "wb") as f:
        f.write(header + directory + body)


if __name__ == "__main__":
    sizes = [256, 128, 64, 48, 32, 16]
    save_multi_size_ico("app_icon.ico", sizes)
    # Сохраним также PNG 256x256 для просмотра
    rgba_256 = render_icon_rgba(256)
    with open("app_icon_preview.png", "wb") as f:
        f.write(encode_png(256, 256, rgba_256))
    print("Icon app_icon.ico and app_icon_preview.png generated successfully!")
