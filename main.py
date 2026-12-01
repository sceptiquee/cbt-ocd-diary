# -*- coding: utf-8 -*-
"""
КПТ и ERP Дневник для работы с ОКР (страх заражения / контаминации).
Десктопное приложение на CustomTkinter с поддержкой Русского и Английского языков.
"""

import ctypes
import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox
import webbrowser
import customtkinter as ctk

from cbt_content import (
    COGNITIVE_DISTORTIONS_I18N,
    COMMON_COMPULSIONS_I18N,
    COMMON_TRIGGERS_I18N,
    HEALTHY_HYGIENE_GUIDELINES_I18N,
    SOS_CARDS_I18N,
    UI_TEXTS,
    build_cbt_helper_suggestion,
)
from database import DiaryDatabase


# Спокойная терапевтическая палитра (Светлая / Темная тема)
COLORS = {
    "bg_main": ("#F4F6F3", "#161D1A"),
    "bg_sidebar": ("#E6ECE4", "#1E2723"),
    "bg_card": ("#FFFFFF", "#232E29"),
    "bg_card_alt": ("#EDF2EB", "#2B3832"),
    "border": ("#D3DDD0", "#35453E"),
    "primary": ("#437A5B", "#52946E"),
    "primary_hover": ("#356349", "#427C5B"),
    "secondary": ("#3B6E8C", "#4D88AB"),
    "secondary_hover": ("#2E5870", "#3D708F"),
    "sos_accent": ("#C86D51", "#D97B5E"),
    "sos_hover": ("#AD593F", "#BF6549"),
    "text_main": ("#1F2A24", "#EAF0EC"),
    "text_muted": ("#5A6B61", "#A3B5AA"),
    "badge_success": ("#D8EFE0", "#244732"),
    "badge_success_text": ("#27633C", "#8CE0A8"),
    "badge_warn": ("#F9EBCF", "#4D3D1E"),
    "badge_warn_text": ("#8A5A10", "#F5CA7B"),
    "badge_Neutral": ("#F2DFDC", "#4A2825"),
    "badge_Neutral_text": ("#8C3B32", "#F09D94"),
}


class OCDTherapyApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Установка уникального ID приложения для Windows, чтобы иконка отображалась на панели задач
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("calmstep.cbt.ocd.diary.2.0")
        except Exception:
            pass

        self.db = DiaryDatabase()
        self.lang = self.db.get_setting("lang", "ru")
        if self.lang not in ("ru", "en"):
            self.lang = "ru"

        self.current_tab_key = "dashboard"

        # Настройки окна
        self.title(self.t("window_title"))
        self.geometry("1280x820")
        self.minsize(1080, 720)

        # Подключение иконки окна (.ico)
        self._apply_window_icon()

        saved_theme = self.db.get_setting("theme", "Dark")
        ctk.set_appearance_mode(saved_theme if saved_theme in ("Dark", "Light") else "Dark")
        ctk.set_default_color_theme("green")

        self.configure(fg_color=COLORS["bg_main"])

        # Состояние SOS-таймера
        self.sos_running = False
        self.sos_remaining_sec = 15 * 60
        self.sos_total_sec = 15 * 60
        self.sos_after_id = None
        self.breathing_after_id = None
        self.breathing_phase = 0
        self.sos_card_index = 0
        self.sos_anxiety_points: list[tuple[int, int]] = []  # (elapsed_sec, anxiety_0_100)

        # Построение интерфейса
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_main_container()

        # Открываем вкладку обзора по умолчанию
        self.select_tab(self.current_tab_key)

    def t(self, key: str, **kwargs) -> str:
        """Возвращает локализованную строку для текущего языка self.lang."""
        text = UI_TEXTS.get(self.lang, UI_TEXTS["ru"]).get(key, key)
        if kwargs:
            return text.format(**kwargs)
        return text

    def _apply_window_icon(self) -> None:
        candidates = []
        if hasattr(sys, "_MEIPASS"):
            candidates.append(os.path.join(sys._MEIPASS, "app_icon.ico"))
        if getattr(sys, "frozen", False):
            candidates.append(os.path.join(os.path.dirname(os.path.abspath(sys.executable)), "app_icon.ico"))
        candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "app_icon.ico"))

        for icon_path in candidates:
            if os.path.exists(icon_path):
                try:
                    self.iconbitmap(icon_path)
                    self.after(250, lambda p=icon_path: self.iconbitmap(p))
                except Exception:
                    pass
                break

    def _switch_language(self, choice: str) -> None:
        new_lang = "en" if choice == "English" else "ru"
        if new_lang == self.lang:
            return

        # Остановим таймеры перед перестроением UI
        if self.sos_after_id:
            self.after_cancel(self.sos_after_id)
            self.sos_after_id = None
            self.sos_running = False
        if self.breathing_after_id:
            self.after_cancel(self.breathing_after_id)
            self.breathing_after_id = None

        self.lang = new_lang
        self.db.set_setting("lang", self.lang)
        self.db.translate_default_erp_steps(self.lang)
        self.title(self.t("window_title"))

        # Перестраиваем сайдбар и основной контейнер на новом языке
        self.sidebar.destroy()
        self.main_area.destroy()
        self._build_sidebar()
        self._build_main_container()
        self.select_tab(self.current_tab_key)

    # =========================================================================
    # БОКОВАЯ ПАНЕЛЬ НАВИГАЦИИ
    # =========================================================================
    def _build_sidebar(self) -> None:
        self.sidebar = ctk.CTkFrame(
            self,
            width=260,
            corner_radius=0,
            fg_color=COLORS["bg_sidebar"],
            border_width=1,
            border_color=COLORS["border"],
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        self.sidebar.grid_rowconfigure(8, weight=1)

        # Заголовок приложения
        title_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        title_frame.grid(row=0, column=0, padx=20, pady=(22, 14), sticky="ew")

        ctk.CTkLabel(
            title_frame,
            text=self.t("app_name"),
            font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x")

        ctk.CTkLabel(
            title_frame,
            text=self.t("app_subtitle"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
            justify="left",
            anchor="w",
        ).pack(fill="x", pady=(4, 0))

        # Кнопка быстрого SOS-режима
        self.btn_nav_sos_hero = ctk.CTkButton(
            self.sidebar,
            text=self.t("sos_hero_btn"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            fg_color=COLORS["sos_accent"],
            hover_color=COLORS["sos_hover"],
            text_color="#FFFFFF",
            height=42,
            corner_radius=10,
            command=lambda: self.select_tab("sos"),
        )
        self.btn_nav_sos_hero.grid(row=1, column=0, padx=16, pady=(4, 14), sticky="ew")

        # Навигационные кнопки
        self.nav_buttons: dict[str, ctk.CTkButton] = {}
        nav_items = [
            ("dashboard", self.t("nav_dashboard")),
            ("diary", self.t("nav_diary")),
            ("sos", self.t("nav_sos")),
            ("erp", self.t("nav_erp")),
            ("distortions", self.t("nav_distortions")),
        ]

        for idx, (tab_key, label) in enumerate(nav_items, start=2):
            btn = ctk.CTkButton(
                self.sidebar,
                text=label,
                font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
                anchor="w",
                height=42,
                corner_radius=10,
                fg_color="transparent",
                text_color=COLORS["text_main"],
                hover_color=COLORS["bg_card_alt"],
                command=lambda k=tab_key: self.select_tab(k),
            )
            btn.grid(row=idx, column=0, padx=14, pady=4, sticky="ew")
            self.nav_buttons[tab_key] = btn

        # Терапевтическая карточка-напоминание внизу сайдбара
        quote_card = ctk.CTkFrame(
            self.sidebar,
            fg_color=COLORS["bg_card"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"],
        )
        quote_card.grid(row=9, column=0, padx=14, pady=(10, 10), sticky="ew")

        ctk.CTkLabel(
            quote_card,
            text=self.t("erp_rule_title"),
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color=COLORS["primary"],
            anchor="w",
        ).pack(fill="x", padx=12, pady=(10, 2))

        ctk.CTkLabel(
            quote_card,
            text=self.t("erp_rule_quote"),
            font=ctk.CTkFont(family="Segoe UI", size=11),
            text_color=COLORS["text_muted"],
            wraplength=205,
            justify="left",
            anchor="w",
        ).pack(fill="x", padx=12, pady=(0, 10))

        # Переключатель языка (RU / EN)
        lang_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        lang_frame.grid(row=10, column=0, padx=16, pady=(0, 8), sticky="ew")

        ctk.CTkLabel(
            lang_frame,
            text=self.t("lang_label"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
        ).pack(side="left")

        self.lang_menu = ctk.CTkOptionMenu(
            lang_frame,
            values=["Русский", "English"],
            width=115,
            height=28,
            fg_color=COLORS["secondary"],
            button_color=COLORS["secondary_hover"],
            button_hover_color=COLORS["secondary_hover"],
            command=self._switch_language,
        )
        self.lang_menu.set("English" if self.lang == "en" else "Русский")
        self.lang_menu.pack(side="right")

        # Переключатель темы
        theme_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        theme_frame.grid(row=11, column=0, padx=16, pady=(0, 8), sticky="ew")

        ctk.CTkLabel(
            theme_frame,
            text=self.t("theme_label"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
        ).pack(side="left")

        dark_lbl = self.t("theme_dark")
        light_lbl = self.t("theme_light")
        self.theme_menu = ctk.CTkOptionMenu(
            theme_frame,
            values=[dark_lbl, light_lbl],
            width=115,
            height=28,
            fg_color=COLORS["primary"],
            button_color=COLORS["primary_hover"],
            button_hover_color=COLORS["primary_hover"],
            command=self._change_appearance_mode,
        )
        cur_mode = ctk.get_appearance_mode()
        self.theme_menu.set(light_lbl if cur_mode == "Light" else dark_lbl)
        self.theme_menu.pack(side="right")

        # Кнопка поддержки автора (DonationAlerts)
        ctk.CTkButton(
            self.sidebar,
            text=self.t("donate_btn"),
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            height=30,
            corner_radius=8,
            fg_color=COLORS["bg_card"],
            hover_color=COLORS["sos_accent"],
            text_color=COLORS["text_main"],
            border_width=1,
            border_color=COLORS["border"],
            command=lambda: webbrowser.open("https://www.donationalerts.com/r/takemegaming"),
        ).grid(row=12, column=0, padx=16, pady=(0, 14), sticky="ew")

    def _change_appearance_mode(self, choice: str) -> None:
        if choice in ("Светлая", "Light"):
            ctk.set_appearance_mode("Light")
            self.db.set_setting("theme", "Light")
        else:
            ctk.set_appearance_mode("Dark")
            self.db.set_setting("theme", "Dark")
        self.after(100, self._refresh_all_canvases)

    def _refresh_all_canvases(self) -> None:
        if hasattr(self, "dashboard_canvas"):
            self._draw_dashboard_chart()
        if hasattr(self, "sos_canvas"):
            self._draw_sos_chart()

    # =========================================================================
    # ГЛАВНЫЙ КОНТЕЙНЕР ВКЛАДОК
    # =========================================================================
    def _build_main_container(self) -> None:
        self.main_area = ctk.CTkFrame(self, fg_color="transparent")
        self.main_area.grid(row=0, column=1, sticky="nsew", padx=20, pady=18)
        self.main_area.grid_columnconfigure(0, weight=1)
        self.main_area.grid_rowconfigure(0, weight=1)

        self.tabs: dict[str, ctk.CTkFrame] = {}

        self.tabs["dashboard"] = self._create_dashboard_tab()
        self.tabs["diary"] = self._create_diary_tab()
        self.tabs["sos"] = self._create_sos_tab()
        self.tabs["erp"] = self._create_erp_tab()
        self.tabs["distortions"] = self._create_distortions_tab()

    def select_tab(self, tab_key: str) -> None:
        self.current_tab_key = tab_key
        for key, frame in self.tabs.items():
            frame.grid_forget()

        for key, btn in self.nav_buttons.items():
            if key == tab_key:
                btn.configure(fg_color=COLORS["primary"], text_color="#FFFFFF")
            else:
                btn.configure(fg_color="transparent", text_color=COLORS["text_main"])

        self.tabs[tab_key].grid(row=0, column=0, sticky="nsew")

        if tab_key == "dashboard":
            self.refresh_dashboard()
        elif tab_key == "diary":
            self.refresh_diary_list()
        elif tab_key == "sos":
            self._draw_sos_chart()
        elif tab_key == "erp":
            self.refresh_erp_ladder()

    # =========================================================================
    # ВКЛАДКА 1: ОБЗОР И СТАТИСТИКА (ДАШБОРД)
    # =========================================================================
    def _create_dashboard_tab(self) -> ctk.CTkFrame:
        frame = ctk.CTkScrollableFrame(self.main_area, fg_color="transparent")
        frame.grid_columnconfigure((0, 1, 2, 3), weight=1)

        banner = ctk.CTkFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        banner.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 16))
        banner.grid_columnconfigure(0, weight=1)

        text_box = ctk.CTkFrame(banner, fg_color="transparent")
        text_box.grid(row=0, column=0, padx=20, pady=16, sticky="ew")

        ctk.CTkLabel(
            text_box,
            text=self.t("dash_welcome_title"),
            font=ctk.CTkFont(family="Segoe UI", size=20, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x")

        ctk.CTkLabel(
            text_box,
            text=self.t("dash_welcome_sub"),
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color=COLORS["text_muted"],
            anchor="w",
            justify="left",
            wraplength=720,
        ).pack(fill="x", pady=(6, 0))

        actions_box = ctk.CTkFrame(banner, fg_color="transparent")
        actions_box.grid(row=0, column=1, padx=20, pady=16, sticky="e")

        ctk.CTkButton(
            actions_box,
            text=self.t("btn_new_entry"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            height=38,
            corner_radius=10,
            command=lambda: self.select_tab("diary"),
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            actions_box,
            text=self.t("btn_export"),
            font=ctk.CTkFont(family="Segoe UI", size=13),
            fg_color=COLORS["secondary"],
            hover_color=COLORS["secondary_hover"],
            height=38,
            corner_radius=10,
            command=self._export_report_dialog,
        ).pack(side="left")

        # 4 Карточки ключевых метрик
        self.stat_cards = {}
        card_specs = [
            ("entries", self.t("card_entries_title"), "0", self.t("card_entries_sub")),
            ("erp_rate", self.t("card_erp_title"), "0%", self.t("card_erp_sub")),
            ("anxiety_drop", self.t("card_drop_title"), "0% → 0%", ""),
            ("erp_steps", self.t("card_steps_title"), "0", ""),
        ]

        for col, (key, title, val, sub) in enumerate(card_specs):
            c = ctk.CTkFrame(
                frame,
                fg_color=COLORS["bg_card"],
                corner_radius=14,
                border_width=1,
                border_color=COLORS["border"],
            )
            c.grid(row=1, column=col, sticky="nsew", padx=(0 if col == 0 else 6, 0 if col == 3 else 6), pady=(0, 16))

            ctk.CTkLabel(
                c,
                text=title,
                font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
                text_color=COLORS["text_muted"],
                anchor="w",
            ).pack(fill="x", padx=16, pady=(14, 4))

            lbl_val = ctk.CTkLabel(
                c,
                text=val,
                font=ctk.CTkFont(family="Segoe UI", size=26, weight="bold"),
                text_color=COLORS["primary"],
                anchor="w",
            )
            lbl_val.pack(fill="x", padx=16, pady=(0, 4))

            lbl_sub = ctk.CTkLabel(
                c,
                text=sub,
                font=ctk.CTkFont(family="Segoe UI", size=11),
                text_color=COLORS["text_muted"],
                anchor="w",
            )
            lbl_sub.pack(fill="x", padx=16, pady=(0, 14))
            self.stat_cards[key] = (lbl_val, lbl_sub)

        # График динамики тревоги (ДО и ПОСЛЕ)
        chart_card = ctk.CTkFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        chart_card.grid(row=2, column=0, columnspan=4, sticky="ew", pady=(0, 16))

        header_row = ctk.CTkFrame(chart_card, fg_color="transparent")
        header_row.pack(fill="x", padx=20, pady=(16, 6))

        ctk.CTkLabel(
            header_row,
            text=self.t("chart_title"),
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color=COLORS["text_main"],
        ).pack(side="left")

        ctk.CTkLabel(
            header_row,
            text=self.t("chart_legend"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
        ).pack(side="right")

        self.dashboard_canvas = tk.Canvas(
            chart_card,
            height=240,
            highlightthickness=0,
            bd=0,
        )
        self.dashboard_canvas.pack(fill="x", padx=20, pady=(4, 18))
        self.dashboard_canvas.bind("<Configure>", lambda e: self._draw_dashboard_chart())

        # Нижний блок из 2 карточек
        bottom_grid = ctk.CTkFrame(frame, fg_color="transparent")
        bottom_grid.grid(row=3, column=0, columnspan=4, sticky="nsew")
        bottom_grid.grid_columnconfigure((0, 1), weight=1)

        hygiene_card = ctk.CTkFrame(
            bottom_grid,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        hygiene_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        ctk.CTkLabel(
            hygiene_card,
            text=self.t("hygiene_title"),
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=18, pady=(16, 8))

        ctk.CTkLabel(
            hygiene_card,
            text=HEALTHY_HYGIENE_GUIDELINES_I18N[self.lang],
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color=COLORS["text_muted"],
            justify="left",
            anchor="w",
            wraplength=450,
        ).pack(fill="x", padx=18, pady=(0, 16))

        wins_card = ctk.CTkFrame(
            bottom_grid,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        wins_card.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

        ctk.CTkLabel(
            wins_card,
            text=self.t("wins_title"),
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=18, pady=(16, 8))

        ctk.CTkLabel(
            wins_card,
            text=self.t("wins_guide"),
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color=COLORS["text_muted"],
            justify="left",
            anchor="w",
            wraplength=450,
        ).pack(fill="x", padx=18, pady=(0, 16))

        return frame

    def refresh_dashboard(self) -> None:
        stats = self.db.get_dashboard_stats()
        self._last_dashboard_stats = stats

        self.stat_cards["entries"][0].configure(text=str(stats["total_entries"]))
        self.stat_cards["entries"][1].configure(
            text=self.t("card_entries_detail", full=stats["resisted_full"], part=stats["resisted_partial"])
        )

        self.stat_cards["erp_rate"][0].configure(text=f"{stats['success_rate']}%")
        self.stat_cards["erp_rate"][1].configure(text=self.t("card_erp_sub"))

        self.stat_cards["anxiety_drop"][0].configure(
            text=f"{stats['avg_before']}% → {stats['avg_after']}%"
        )
        drop = max(0, round(stats["avg_before"] - stats["avg_after"], 1))
        self.stat_cards["anxiety_drop"][1].configure(text=self.t("card_drop_sub", drop=drop))

        total_practices = stats["total_erp_practices"] + stats["sos_count"]
        self.stat_cards["erp_steps"][0].configure(text=str(total_practices))
        self.stat_cards["erp_steps"][1].configure(
            text=self.t(
                "card_steps_sub",
                m=stats["mastered_steps"],
                t=stats["total_steps"],
                mins=stats["total_sos_minutes"],
            )
        )

        self._draw_dashboard_chart()

    def _draw_dashboard_chart(self) -> None:
        canvas = self.dashboard_canvas
        canvas.delete("all")

        is_dark = ctk.get_appearance_mode() == "Dark"
        bg_col = "#232E29" if is_dark else "#FFFFFF"
        grid_col = "#32423A" if is_dark else "#E5ECE3"
        text_col = "#A3B5AA" if is_dark else "#5A6B61"
        before_col = "#D97B5E"
        after_col = "#52946E"

        canvas.configure(bg=bg_col)
        w = max(canvas.winfo_width(), 600)
        h = max(canvas.winfo_height(), 240)

        pad_left, pad_right, pad_top, pad_bottom = 48, 28, 22, 36
        plot_w = w - pad_left - pad_right
        plot_h = h - pad_top - pad_bottom

        for level in (0, 25, 50, 75, 100):
            y = pad_top + plot_h - (level / 100.0) * plot_h
            canvas.create_line(pad_left, y, w - pad_right, y, fill=grid_col, dash=(3, 3))
            canvas.create_text(
                pad_left - 10,
                y,
                text=f"{level}%",
                fill=text_col,
                anchor="e",
                font=("Segoe UI", 9),
            )

        stats = getattr(self, "_last_dashboard_stats", None) or self.db.get_dashboard_stats()
        data = stats.get("chart_data", [])

        if not data:
            canvas.create_text(
                w / 2,
                h / 2,
                text=self.t("chart_empty"),
                fill=text_col,
                font=("Segoe UI", 11),
            )
            return

        n = len(data)
        step_x = plot_w / max(1, n - 1) if n > 1 else 0

        pts_before = []
        pts_after = []

        for i, item in enumerate(data):
            x = pad_left + (i * step_x if n > 1 else plot_w / 2)
            yb = pad_top + plot_h - (item["anxiety_before"] / 100.0) * plot_h
            ya = pad_top + plot_h - (item["anxiety_after"] / 100.0) * plot_h
            pts_before.append((x, yb, item["anxiety_before"]))
            pts_after.append((x, ya, item["anxiety_after"]))

            date_lbl = item["created_at"][5:10]
            canvas.create_text(
                x,
                h - 14,
                text=date_lbl,
                fill=text_col,
                font=("Segoe UI", 9),
            )

        if len(pts_before) > 1:
            for i in range(len(pts_before) - 1):
                canvas.create_line(
                    pts_before[i][0],
                    pts_before[i][1],
                    pts_before[i + 1][0],
                    pts_before[i + 1][1],
                    fill=before_col,
                    width=2.5,
                )
                canvas.create_line(
                    pts_after[i][0],
                    pts_after[i][1],
                    pts_after[i + 1][0],
                    pts_after[i + 1][1],
                    fill=after_col,
                    width=2.5,
                )

        for x, y, val in pts_before:
            canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill=before_col, outline=bg_col, width=1.5)
            canvas.create_text(x, y - 11, text=f"{val}", fill=before_col, font=("Segoe UI", 8, "bold"))

        for x, y, val in pts_after:
            canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill=after_col, outline=bg_col, width=1.5)
            canvas.create_text(x, y + 12, text=f"{val}", fill=after_col, font=("Segoe UI", 8, "bold"))

    def _export_report_dialog(self) -> None:
        filepath = filedialog.asksaveasfilename(
            title=self.t("export_dialog_title"),
            defaultextension=".txt",
            initialfile=self.t("export_default_name"),
            filetypes=[("Text File", "*.txt"), ("All Files", "*.*")],
        )
        if filepath:
            try:
                self.db.export_report_to_file(filepath, lang=self.lang)
                messagebox.showinfo(
                    self.t("export_ok_title"),
                    self.t("export_ok_msg", path=filepath),
                )
            except Exception as e:
                messagebox.showerror("Error", str(e))

    # =========================================================================
    # ВКЛАДКА 2: ДНЕВНИК ТРИГГЕРОВ И МЫСЛЕЙ (КПТ + ERP)
    # =========================================================================
    def _create_diary_tab(self) -> ctk.CTkFrame:
        frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        frame.grid_columnconfigure(0, weight=5)
        frame.grid_columnconfigure(1, weight=5)
        frame.grid_rowconfigure(0, weight=1)

        form_scroll = ctk.CTkScrollableFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        form_scroll.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        form_scroll.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            form_scroll,
            text=self.t("diary_form_title"),
            font=ctk.CTkFont(family="Segoe UI", size=17, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=16, pady=(14, 4))

        ctk.CTkLabel(
            form_scroll,
            text=self.t("diary_form_sub"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
            anchor="w",
        ).pack(fill="x", padx=16, pady=(0, 12))

        # 1. Триггер
        ctk.CTkLabel(
            form_scroll,
            text=self.t("diary_f1"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=16, pady=(4, 4))

        self.trigger_preset_menu = ctk.CTkOptionMenu(
            form_scroll,
            values=[self.t("diary_trigger_preset")] + COMMON_TRIGGERS_I18N[self.lang],
            fg_color=COLORS["bg_card_alt"],
            button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
            text_color=COLORS["text_main"],
            command=self._on_trigger_preset_selected,
        )
        self.trigger_preset_menu.pack(fill="x", padx=16, pady=(0, 6))

        self.entry_trigger = ctk.CTkEntry(
            form_scroll,
            placeholder_text=self.t("diary_trigger_ph"),
            height=36,
        )
        self.entry_trigger.pack(fill="x", padx=16, pady=(0, 12))

        # 2. Навязчивая мысль (Обсессия)
        ctk.CTkLabel(
            form_scroll,
            text=self.t("diary_f2"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=16, pady=(0, 4))

        self.txt_obsession = ctk.CTkTextbox(form_scroll, height=62, corner_radius=8)
        self.txt_obsession.pack(fill="x", padx=16, pady=(0, 12))

        # 3. Уровень тревоги ДО
        self.lbl_anxiety_before = ctk.CTkLabel(
            form_scroll,
            text=self.t("diary_f3", val=60),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["sos_accent"],
            anchor="w",
        )
        self.lbl_anxiety_before.pack(fill="x", padx=16, pady=(0, 4))

        self.slider_anxiety_before = ctk.CTkSlider(
            form_scroll,
            from_=0,
            to=100,
            number_of_steps=20,
            button_color=COLORS["sos_accent"],
            progress_color=COLORS["sos_accent"],
            command=lambda v: self.lbl_anxiety_before.configure(
                text=self.t("diary_f3", val=int(v))
            ),
        )
        self.slider_anxiety_before.set(60)
        self.slider_anxiety_before.pack(fill="x", padx=16, pady=(0, 12))

        # 4. Когнитивные искажения (чекбоксы)
        ctk.CTkLabel(
            form_scroll,
            text=self.t("diary_f4"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=16, pady=(0, 4))

        dist_box = ctk.CTkFrame(form_scroll, fg_color=COLORS["bg_card_alt"], corner_radius=10)
        dist_box.pack(fill="x", padx=16, pady=(0, 12))
        dist_box.grid_columnconfigure((0, 1), weight=1)

        self.distortion_vars: dict[str, ctk.BooleanVar] = {}
        for idx, d in enumerate(COGNITIVE_DISTORTIONS_I18N[self.lang]):
            var = ctk.BooleanVar(value=False)
            self.distortion_vars[d["short"]] = var
            cb = ctk.CTkCheckBox(
                dist_box,
                text=d["short"],
                variable=var,
                font=ctk.CTkFont(family="Segoe UI", size=12),
                checkbox_width=20,
                checkbox_height=20,
                fg_color=COLORS["primary"],
            )
            cb.grid(row=idx // 2, column=idx % 2, padx=10, pady=6, sticky="w")

        # 5. Желаемый ритуал (Компульсия)
        ctk.CTkLabel(
            form_scroll,
            text=self.t("diary_f5"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=16, pady=(0, 4))

        self.compulsion_preset_menu = ctk.CTkOptionMenu(
            form_scroll,
            values=[self.t("diary_comp_preset")] + COMMON_COMPULSIONS_I18N[self.lang],
            fg_color=COLORS["bg_card_alt"],
            button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
            text_color=COLORS["text_main"],
            command=self._on_compulsion_preset_selected,
        )
        self.compulsion_preset_menu.pack(fill="x", padx=16, pady=(0, 6))

        self.entry_compulsion = ctk.CTkEntry(
            form_scroll,
            placeholder_text=self.t("diary_comp_ph"),
            height=36,
        )
        self.entry_compulsion.pack(fill="x", padx=16, pady=(0, 12))

        # 6. Решение ERP (Предотвращение реакции)
        ctk.CTkLabel(
            form_scroll,
            text=self.t("diary_f6"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=16, pady=(0, 4))

        erp_row = ctk.CTkFrame(form_scroll, fg_color="transparent")
        erp_row.pack(fill="x", padx=16, pady=(0, 12))

        out_res = self.t("outcome_resisted")
        out_del = self.t("outcome_delayed")
        out_per = self.t("outcome_performed")
        self.erp_outcome_var = ctk.StringVar(value=out_res)
        self.seg_erp_outcome = ctk.CTkSegmentedButton(
            erp_row,
            values=[out_res, out_del, out_per],
            variable=self.erp_outcome_var,
            selected_color=COLORS["primary"],
            selected_hover_color=COLORS["primary_hover"],
        )
        self.seg_erp_outcome.pack(fill="x", pady=(0, 6))

        delay_subrow = ctk.CTkFrame(erp_row, fg_color="transparent")
        delay_subrow.pack(fill="x")
        ctk.CTkLabel(
            delay_subrow,
            text=self.t("diary_delay_lbl"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
        ).pack(side="left")

        self.entry_delay_mins = ctk.CTkEntry(delay_subrow, width=70, height=30)
        self.entry_delay_mins.insert(0, "15")
        self.entry_delay_mins.pack(side="left", padx=8)

        # 7. Здоровый КПТ-ответ
        resp_header = ctk.CTkFrame(form_scroll, fg_color="transparent")
        resp_header.pack(fill="x", padx=16, pady=(0, 4))

        ctk.CTkLabel(
            resp_header,
            text=self.t("diary_f7"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
        ).pack(side="left")

        ctk.CTkButton(
            resp_header,
            text=self.t("btn_ai_helper"),
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            fg_color=COLORS["secondary"],
            hover_color=COLORS["secondary_hover"],
            height=28,
            corner_radius=8,
            command=self._generate_cbt_response_into_box,
        ).pack(side="right")

        self.txt_cbt_response = ctk.CTkTextbox(form_scroll, height=95, corner_radius=8)
        self.txt_cbt_response.pack(fill="x", padx=16, pady=(0, 12))

        # 8. Уровень тревоги ПОСЛЕ
        self.lbl_anxiety_after = ctk.CTkLabel(
            form_scroll,
            text=self.t("diary_f8", val=30),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["primary"],
            anchor="w",
        )
        self.lbl_anxiety_after.pack(fill="x", padx=16, pady=(0, 4))

        self.slider_anxiety_after = ctk.CTkSlider(
            form_scroll,
            from_=0,
            to=100,
            number_of_steps=20,
            button_color=COLORS["primary"],
            progress_color=COLORS["primary"],
            command=lambda v: self.lbl_anxiety_after.configure(
                text=self.t("diary_f8", val=int(v))
            ),
        )
        self.slider_anxiety_after.set(30)
        self.slider_anxiety_after.pack(fill="x", padx=16, pady=(0, 14))

        # Кнопка сохранения
        ctk.CTkButton(
            form_scroll,
            text=self.t("btn_save_diary"),
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            height=44,
            corner_radius=10,
            command=self._save_diary_entry,
        ).pack(fill="x", padx=16, pady=(0, 18))

        # --- ПРАВАЯ КОЛОНКА: Список записей дневника ---
        right_panel = ctk.CTkFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        right_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        right_panel.grid_columnconfigure(0, weight=1)
        right_panel.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(
            right_panel,
            text=self.t("diary_list_title"),
            font=ctk.CTkFont(family="Segoe UI", size=17, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).grid(row=0, column=0, padx=16, pady=(14, 8), sticky="ew")

        search_row = ctk.CTkFrame(right_panel, fg_color="transparent")
        search_row.grid(row=1, column=0, padx=16, pady=(0, 10), sticky="ew")
        search_row.grid_columnconfigure(0, weight=1)

        self.entry_search_diary = ctk.CTkEntry(
            search_row,
            placeholder_text=self.t("diary_search_ph"),
            height=34,
        )
        self.entry_search_diary.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self.entry_search_diary.bind("<KeyRelease>", lambda e: self.refresh_diary_list())

        ctk.CTkButton(
            search_row,
            text=self.t("btn_search"),
            width=75,
            height=34,
            fg_color=COLORS["secondary"],
            hover_color=COLORS["secondary_hover"],
            command=self.refresh_diary_list,
        ).grid(row=0, column=1)

        self.diary_list_scroll = ctk.CTkScrollableFrame(right_panel, fg_color="transparent")
        self.diary_list_scroll.grid(row=2, column=0, padx=10, pady=(0, 12), sticky="nsew")
        self.diary_list_scroll.grid_columnconfigure(0, weight=1)

        return frame

    def _on_trigger_preset_selected(self, choice: str) -> None:
        if not choice.startswith("—"):
            self.entry_trigger.delete(0, "end")
            self.entry_trigger.insert(0, choice)

    def _on_compulsion_preset_selected(self, choice: str) -> None:
        if not choice.startswith("—"):
            self.entry_compulsion.delete(0, "end")
            self.entry_compulsion.insert(0, choice)

    def _generate_cbt_response_into_box(self) -> None:
        trigger = self.entry_trigger.get().strip()
        thought = self.txt_obsession.get("1.0", "end").strip()
        selected_distortions = [name for name, var in self.distortion_vars.items() if var.get()]
        outcome = self.erp_outcome_var.get()

        suggestion = build_cbt_helper_suggestion(trigger, thought, selected_distortions, outcome, lang=self.lang)
        self.txt_cbt_response.delete("1.0", "end")
        self.txt_cbt_response.insert("1.0", suggestion)

    def _save_diary_entry(self) -> None:
        trigger = self.entry_trigger.get().strip()
        thought = self.txt_obsession.get("1.0", "end").strip()
        compulsion = self.entry_compulsion.get().strip()
        cbt_resp = self.txt_cbt_response.get("1.0", "end").strip()

        if not trigger and not thought:
            messagebox.showwarning(self.t("warn_fill_title"), self.t("warn_fill_msg"))
            return

        selected_distortions = [name for name, var in self.distortion_vars.items() if var.get()]
        outcome = self.erp_outcome_var.get()

        if not cbt_resp:
            cbt_resp = build_cbt_helper_suggestion(trigger, thought, selected_distortions, outcome, lang=self.lang)

        try:
            delay_mins = int(self.entry_delay_mins.get().strip() or "0")
        except ValueError:
            delay_mins = 0

        default_tr = "Contamination trigger" if self.lang == "en" else "Триггер заражения"
        default_th = "Fear of contamination" if self.lang == "en" else "Страх заразиться"
        default_cp = "Washing / checking" if self.lang == "en" else "Мытье / проверка"

        self.db.add_diary_entry(
            trigger_text=trigger or default_tr,
            obsession_thought=thought or default_th,
            anxiety_before=int(self.slider_anxiety_before.get()),
            distortions=selected_distortions,
            compulsion_urge=compulsion or default_cp,
            erp_outcome=outcome,
            delay_minutes=delay_mins,
            cbt_response=cbt_resp,
            anxiety_after=int(self.slider_anxiety_after.get()),
            lang=self.lang,
        )

        self.entry_trigger.delete(0, "end")
        self.txt_obsession.delete("1.0", "end")
        self.entry_compulsion.delete(0, "end")
        self.txt_cbt_response.delete("1.0", "end")
        for var in self.distortion_vars.values():
            var.set(False)

        self.refresh_diary_list()

    def refresh_diary_list(self) -> None:
        for child in self.diary_list_scroll.winfo_children():
            child.destroy()

        query = self.entry_search_diary.get() if hasattr(self, "entry_search_diary") else ""
        entries = self.db.get_diary_entries(query)

        if not entries:
            ctk.CTkLabel(
                self.diary_list_scroll,
                text=self.t("diary_empty"),
                font=ctk.CTkFont(family="Segoe UI", size=13),
                text_color=COLORS["text_muted"],
                justify="center",
            ).pack(pady=40)
            return

        for item in entries:
            card = ctk.CTkFrame(
                self.diary_list_scroll,
                fg_color=COLORS["bg_card_alt"],
                corner_radius=12,
                border_width=1,
                border_color=COLORS["border"],
            )
            card.pack(fill="x", padx=4, pady=6)

            top_bar = ctk.CTkFrame(card, fg_color="transparent")
            top_bar.pack(fill="x", padx=12, pady=(10, 4))

            ctk.CTkLabel(
                top_bar,
                text=f"🗓 {item['created_at']}",
                font=ctk.CTkFont(family="Segoe UI", size=11),
                text_color=COLORS["text_muted"],
            ).pack(side="left")

            outcome = item["erp_outcome"]
            if outcome in ("Удержался от ритуала", "Resisted ritual"):
                b_bg, b_fg = COLORS["badge_success"], COLORS["badge_success_text"]
                disp_out = self.t("outcome_resisted")
            elif outcome in ("Отсрочил / Сократил ритуал", "Delayed / Reduced ritual"):
                b_bg, b_fg = COLORS["badge_warn"], COLORS["badge_warn_text"]
                disp_out = self.t("outcome_delayed")
            else:
                b_bg, b_fg = COLORS["badge_Neutral"], COLORS["badge_Neutral_text"]
                disp_out = self.t("outcome_performed")

            badge = ctk.CTkLabel(
                top_bar,
                text=f"  {disp_out}  ",
                font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
                fg_color=b_bg,
                text_color=b_fg,
                corner_radius=6,
            )
            badge.pack(side="right", padx=(6, 0))

            ctk.CTkLabel(
                top_bar,
                text=self.t("lbl_anxiety_short", b=item["anxiety_before"], a=item["anxiety_after"]),
                font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
                text_color=COLORS["primary"],
            ).pack(side="right", padx=6)

            ctk.CTkLabel(
                card,
                text=self.t("lbl_trigger_item", t=item["trigger_text"]),
                font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
                text_color=COLORS["text_main"],
                anchor="w",
                justify="left",
                wraplength=460,
            ).pack(fill="x", padx=12, pady=(2, 2))

            ctk.CTkLabel(
                card,
                text=self.t("lbl_thought_item", t=item["obsession_thought"]),
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color=COLORS["text_muted"],
                anchor="w",
                justify="left",
                wraplength=460,
            ).pack(fill="x", padx=12, pady=(0, 4))

            ctk.CTkLabel(
                card,
                text=self.t("lbl_meta_item", d=item["distortions"], c=item["compulsion_urge"]),
                font=ctk.CTkFont(family="Segoe UI", size=11),
                text_color=COLORS["text_muted"],
                anchor="w",
                justify="left",
                wraplength=460,
            ).pack(fill="x", padx=12, pady=(0, 6))

            resp_frame = ctk.CTkFrame(card, fg_color=COLORS["bg_card"], corner_radius=8)
            resp_frame.pack(fill="x", padx=12, pady=(0, 8))

            ctk.CTkLabel(
                resp_frame,
                text=self.t("lbl_cbt_item", r=item["cbt_response"]),
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color=COLORS["text_main"],
                anchor="w",
                justify="left",
                wraplength=440,
            ).pack(fill="x", padx=10, pady=8)

            btn_row = ctk.CTkFrame(card, fg_color="transparent")
            btn_row.pack(fill="x", padx=12, pady=(0, 8))

            ctk.CTkButton(
                btn_row,
                text=self.t("btn_delete_entry"),
                width=110,
                height=26,
                font=ctk.CTkFont(family="Segoe UI", size=11),
                fg_color="transparent",
                hover_color=COLORS["badge_Neutral"],
                text_color=COLORS["text_muted"],
                command=lambda eid=item["id"]: self._delete_diary_item(eid),
            ).pack(side="right")

    def _delete_diary_item(self, entry_id: int) -> None:
        if messagebox.askyesno(self.t("confirm_del_title"), self.t("confirm_del_msg")):
            self.db.delete_diary_entry(entry_id)
            self.refresh_diary_list()

    # =========================================================================
    # ВКЛАДКА 3: SOS-ТАЙМЕР ОТСРОЧКИ РИТУАЛА («СЕРФИНГ ТРЕВОГИ»)
    # =========================================================================
    def _create_sos_tab(self) -> ctk.CTkFrame:
        frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        frame.grid_columnconfigure(0, weight=5)
        frame.grid_columnconfigure(1, weight=5)
        frame.grid_rowconfigure(0, weight=1)

        left_card = ctk.CTkFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        left_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        ctk.CTkLabel(
            left_card,
            text=self.t("sos_title"),
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=20, pady=(18, 4))

        ctk.CTkLabel(
            left_card,
            text=self.t("sos_sub"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
            justify="left",
            anchor="w",
            wraplength=480,
        ).pack(fill="x", padx=20, pady=(0, 12))

        self.entry_sos_urge = ctk.CTkEntry(
            left_card,
            placeholder_text=self.t("sos_urge_ph"),
            height=36,
        )
        self.entry_sos_urge.pack(fill="x", padx=20, pady=(0, 10))

        dur_row = ctk.CTkFrame(left_card, fg_color="transparent")
        dur_row.pack(fill="x", padx=20, pady=(0, 10))

        ctk.CTkLabel(
            dur_row,
            text=self.t("sos_dur_lbl"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
        ).pack(side="left", padx=(0, 10))

        for mins in (5, 10, 15, 20, 30):
            ctk.CTkButton(
                dur_row,
                text=self.t("sos_min_unit", m=mins),
                width=62,
                height=30,
                fg_color=COLORS["bg_card_alt"],
                hover_color=COLORS["primary"],
                text_color=COLORS["text_main"],
                command=lambda m=mins: self._set_sos_duration(m),
            ).pack(side="left", padx=3)

        timer_box = ctk.CTkFrame(left_card, fg_color=COLORS["bg_card_alt"], corner_radius=14)
        timer_box.pack(fill="x", padx=20, pady=(4, 12))

        self.lbl_sos_timer = ctk.CTkLabel(
            timer_box,
            text="15:00",
            font=ctk.CTkFont(family="Segoe UI", size=54, weight="bold"),
            text_color=COLORS["primary"],
        )
        self.lbl_sos_timer.pack(pady=(12, 4))

        self.sos_progressbar = ctk.CTkProgressBar(
            timer_box,
            height=10,
            progress_color=COLORS["primary"],
        )
        self.sos_progressbar.set(0)
        self.sos_progressbar.pack(fill="x", padx=24, pady=(0, 14))

        ctrl_row = ctk.CTkFrame(left_card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=20, pady=(0, 14))
        ctrl_row.grid_columnconfigure((0, 1, 2), weight=1)

        self.btn_sos_start = ctk.CTkButton(
            ctrl_row,
            text=self.t("btn_sos_start"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            height=40,
            command=self._toggle_sos_timer,
        )
        self.btn_sos_start.grid(row=0, column=0, padx=(0, 5), sticky="ew")

        ctk.CTkButton(
            ctrl_row,
            text=self.t("btn_sos_reset"),
            font=ctk.CTkFont(family="Segoe UI", size=13),
            fg_color=COLORS["bg_card_alt"],
            hover_color=COLORS["border"],
            text_color=COLORS["text_main"],
            height=40,
            command=self._reset_sos_timer,
        ).grid(row=0, column=1, padx=5, sticky="ew")

        ctk.CTkButton(
            ctrl_row,
            text=self.t("btn_sos_done"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            fg_color=COLORS["secondary"],
            hover_color=COLORS["secondary_hover"],
            height=40,
            command=lambda: self._finish_sos_session(resisted=True),
        ).grid(row=0, column=2, padx=(5, 0), sticky="ew")

        measure_box = ctk.CTkFrame(
            left_card,
            fg_color=COLORS["bg_card_alt"],
            corner_radius=12,
        )
        measure_box.pack(fill="both", expand=True, padx=20, pady=(0, 16))

        m_top = ctk.CTkFrame(measure_box, fg_color="transparent")
        m_top.pack(fill="x", padx=14, pady=(10, 4))

        self.lbl_sos_current_anx = ctk.CTkLabel(
            m_top,
            text=self.t("sos_measure_lbl", val=75),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
        )
        self.lbl_sos_current_anx.pack(side="left")

        ctk.CTkButton(
            m_top,
            text=self.t("btn_sos_mark"),
            height=28,
            fg_color=COLORS["sos_accent"],
            hover_color=COLORS["sos_hover"],
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            command=self._record_sos_anxiety_point,
        ).pack(side="right")

        self.slider_sos_anxiety = ctk.CTkSlider(
            measure_box,
            from_=0,
            to=100,
            number_of_steps=20,
            button_color=COLORS["sos_accent"],
            progress_color=COLORS["sos_accent"],
            command=lambda v: self.lbl_sos_current_anx.configure(
                text=self.t("sos_measure_lbl", val=int(v))
            ),
        )
        self.slider_sos_anxiety.set(75)
        self.slider_sos_anxiety.pack(fill="x", padx=14, pady=(2, 8))

        self.sos_canvas = tk.Canvas(measure_box, height=160, highlightthickness=0, bd=0)
        self.sos_canvas.pack(fill="both", expand=True, padx=14, pady=(0, 12))
        self.sos_canvas.bind("<Configure>", lambda e: self._draw_sos_chart())

        # --- ПРАВАЯ ЧАСТЬ ---
        right_card = ctk.CTkFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        right_card.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(
            right_card,
            text=self.t("sos_right_title"),
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=20, pady=(18, 8))

        cards = SOS_CARDS_I18N[self.lang]
        self.sos_card_index = self.sos_card_index % len(cards)

        cbt_prompt_box = ctk.CTkFrame(
            right_card,
            fg_color=COLORS["bg_card_alt"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"],
        )
        cbt_prompt_box.pack(fill="x", padx=20, pady=(0, 14))

        self.lbl_sos_card_title = ctk.CTkLabel(
            cbt_prompt_box,
            text=cards[self.sos_card_index]["title"],
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            text_color=COLORS["primary"],
            anchor="w",
        )
        self.lbl_sos_card_title.pack(fill="x", padx=16, pady=(14, 6))

        self.lbl_sos_card_text = ctk.CTkLabel(
            cbt_prompt_box,
            text=cards[self.sos_card_index]["text"],
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color=COLORS["text_main"],
            justify="left",
            anchor="w",
            wraplength=460,
        )
        self.lbl_sos_card_text.pack(fill="x", padx=16, pady=(0, 12))

        card_nav = ctk.CTkFrame(cbt_prompt_box, fg_color="transparent")
        card_nav.pack(fill="x", padx=16, pady=(0, 12))

        ctk.CTkButton(
            card_nav,
            text=self.t("btn_prev_card"),
            width=150,
            height=30,
            fg_color=COLORS["bg_card"],
            text_color=COLORS["text_main"],
            hover_color=COLORS["border"],
            command=lambda: self._switch_sos_card(-1),
        ).pack(side="left")

        ctk.CTkButton(
            card_nav,
            text=self.t("btn_next_card"),
            width=150,
            height=30,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            command=lambda: self._switch_sos_card(1),
        ).pack(side="right")

        breath_box = ctk.CTkFrame(
            right_card,
            fg_color=COLORS["bg_card_alt"],
            corner_radius=12,
        )
        breath_box.pack(fill="x", padx=20, pady=(0, 14))

        ctk.CTkLabel(
            breath_box,
            text=self.t("breath_title"),
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=16, pady=(12, 4))

        self.lbl_breath_instruction = ctk.CTkLabel(
            breath_box,
            text=self.t("breath_idle"),
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            text_color=COLORS["secondary"],
        )
        self.lbl_breath_instruction.pack(pady=10)

        self.btn_breath_toggle = ctk.CTkButton(
            breath_box,
            text=self.t("btn_breath_start"),
            height=34,
            fg_color=COLORS["secondary"],
            hover_color=COLORS["secondary_hover"],
            command=self._toggle_breathing_guide,
        )
        self.btn_breath_toggle.pack(pady=(0, 12))

        ctk.CTkLabel(
            right_card,
            text=self.t("sos_hist_title"),
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=20, pady=(0, 6))

        self.sos_history_scroll = ctk.CTkScrollableFrame(right_card, fg_color="transparent")
        self.sos_history_scroll.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        self._refresh_sos_history()
        return frame

    def _set_sos_duration(self, minutes: int) -> None:
        if self.sos_running:
            self._toggle_sos_timer()
        self.sos_total_sec = minutes * 60
        self.sos_remaining_sec = self.sos_total_sec
        self.lbl_sos_timer.configure(text=f"{minutes:02d}:00")
        self.sos_progressbar.set(0)
        self.sos_anxiety_points.clear()
        self._draw_sos_chart()

    def _toggle_sos_timer(self) -> None:
        if self.sos_running:
            self.sos_running = False
            self.btn_sos_start.configure(text=self.t("btn_sos_resume"))
            if self.sos_after_id:
                self.after_cancel(self.sos_after_id)
                self.sos_after_id = None
        else:
            self.sos_running = True
            self.btn_sos_start.configure(text=self.t("btn_sos_pause"))
            if not self.sos_anxiety_points:
                self._record_sos_anxiety_point()
            self._tick_sos_timer()

    def _tick_sos_timer(self) -> None:
        if not self.sos_running:
            return
        if self.sos_remaining_sec > 0:
            self.sos_remaining_sec -= 1
            mins = self.sos_remaining_sec // 60
            secs = self.sos_remaining_sec % 60
            self.lbl_sos_timer.configure(text=f"{mins:02d}:{secs:02d}")
            elapsed = self.sos_total_sec - self.sos_remaining_sec
            self.sos_progressbar.set(elapsed / max(1, self.sos_total_sec))
            self.sos_after_id = self.after(1000, self._tick_sos_timer)
        else:
            self.sos_running = False
            self.btn_sos_start.configure(text=self.t("btn_sos_start"))
            self._record_sos_anxiety_point()
            messagebox.showinfo(self.t("sos_done_popup_title"), self.t("sos_done_popup_msg"))

    def _reset_sos_timer(self) -> None:
        if self.sos_running:
            self._toggle_sos_timer()
        self.sos_remaining_sec = self.sos_total_sec
        mins = self.sos_total_sec // 60
        self.lbl_sos_timer.configure(text=f"{mins:02d}:00")
        self.sos_progressbar.set(0)
        self.sos_anxiety_points.clear()
        self._draw_sos_chart()

    def _record_sos_anxiety_point(self) -> None:
        elapsed = self.sos_total_sec - self.sos_remaining_sec
        val = int(self.slider_sos_anxiety.get())
        self.sos_anxiety_points.append((elapsed, val))
        self._draw_sos_chart()

    def _draw_sos_chart(self) -> None:
        if not hasattr(self, "sos_canvas"):
            return
        canvas = self.sos_canvas
        canvas.delete("all")

        is_dark = ctk.get_appearance_mode() == "Dark"
        bg_col = "#2B3832" if is_dark else "#EDF2EB"
        grid_col = "#3A4B43" if is_dark else "#D6E0D3"
        text_col = "#A3B5AA" if is_dark else "#5A6B61"
        line_col = "#52946E"

        canvas.configure(bg=bg_col)
        w = max(canvas.winfo_width(), 360)
        h = max(canvas.winfo_height(), 150)
        pad_l, pad_r, pad_t, pad_b = 38, 18, 16, 24
        pw = w - pad_l - pad_r
        ph = h - pad_t - pad_b

        for lvl in (0, 50, 100):
            y = pad_t + ph - (lvl / 100.0) * ph
            canvas.create_line(pad_l, y, w - pad_r, y, fill=grid_col, dash=(2, 2))
            canvas.create_text(pad_l - 6, y, text=f"{lvl}%", fill=text_col, anchor="e", font=("Segoe UI", 8))

        if not self.sos_anxiety_points:
            canvas.create_text(
                w / 2,
                h / 2,
                text=self.t("sos_chart_empty"),
                fill=text_col,
                justify="center",
                font=("Segoe UI", 10),
            )
            return

        pts = []
        n = len(self.sos_anxiety_points)
        for idx, (elapsed, val) in enumerate(self.sos_anxiety_points):
            x = pad_l + (idx / max(1, n - 1)) * pw if n > 1 else pad_l + pw / 2
            y = pad_t + ph - (val / 100.0) * ph
            pts.append((x, y, val, elapsed))

        if len(pts) > 1:
            for i in range(len(pts) - 1):
                canvas.create_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], fill=line_col, width=2.5)

        for x, y, val, elapsed in pts:
            canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill=line_col, outline=bg_col, width=1.5)
            canvas.create_text(x, y - 10, text=f"{val}%", fill=line_col, font=("Segoe UI", 8, "bold"))

    def _finish_sos_session(self, resisted: bool) -> None:
        if self.sos_running:
            self._toggle_sos_timer()

        elapsed = max(60, self.sos_total_sec - self.sos_remaining_sec)
        start_anx = self.sos_anxiety_points[0][1] if self.sos_anxiety_points else int(self.slider_sos_anxiety.get())
        end_anx = int(self.slider_sos_anxiety.get())
        default_urge = "Urge to wash hands / check cleanliness" if self.lang == "en" else "Потребность помыть руки / проверить чистоту"
        urge = self.entry_sos_urge.get().strip() or default_urge

        self.db.add_sos_session(
            urge_description=urge,
            duration_seconds=elapsed,
            anxiety_start=start_anx,
            anxiety_end=end_anx,
            resisted=resisted,
        )
        self.entry_sos_urge.delete(0, "end")
        self._reset_sos_timer()
        self._refresh_sos_history()
        messagebox.showinfo(
            self.t("sos_saved_title"),
            self.t("sos_saved_msg", s=start_anx, e=end_anx),
        )

    def _refresh_sos_history(self) -> None:
        for child in self.sos_history_scroll.winfo_children():
            child.destroy()

        sessions = self.db.get_sos_sessions(limit=15)
        if not sessions:
            ctk.CTkLabel(
                self.sos_history_scroll,
                text=self.t("sos_hist_empty"),
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color=COLORS["text_muted"],
            ).pack(pady=16)
            return

        for s in sessions:
            row = ctk.CTkFrame(self.sos_history_scroll, fg_color=COLORS["bg_card_alt"], corner_radius=8)
            row.pack(fill="x", pady=4)

            mins = max(1, round(s["duration_seconds"] / 60))
            ctk.CTkLabel(
                row,
                text=self.t("sos_hist_item", dt=s["created_at"], m=mins, s=s["anxiety_start"], e=s["anxiety_end"]),
                font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
                text_color=COLORS["primary"],
                anchor="w",
            ).pack(fill="x", padx=10, pady=(6, 2))

            ctk.CTkLabel(
                row,
                text=self.t("sos_hist_urge", u=s["urge_description"]),
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color=COLORS["text_main"],
                anchor="w",
            ).pack(fill="x", padx=10, pady=(0, 6))

    def _switch_sos_card(self, delta: int) -> None:
        cards = SOS_CARDS_I18N[self.lang]
        self.sos_card_index = (self.sos_card_index + delta) % len(cards)
        card = cards[self.sos_card_index]
        self.lbl_sos_card_title.configure(text=card["title"])
        self.lbl_sos_card_text.configure(text=card["text"])

    def _toggle_breathing_guide(self) -> None:
        if self.breathing_after_id:
            self.after_cancel(self.breathing_after_id)
            self.breathing_after_id = None
            self.lbl_breath_instruction.configure(text=self.t("breath_idle"))
            self.btn_breath_toggle.configure(text=self.t("btn_breath_start"))
        else:
            self.breathing_phase = 0
            self.btn_breath_toggle.configure(text=self.t("btn_breath_stop"))
            self._run_breathing_cycle()

    def _run_breathing_cycle(self) -> None:
        phases = [
            (self.t("breath_in"), 4000, COLORS["primary"]),
            (self.t("breath_hold"), 4000, COLORS["secondary"]),
            (self.t("breath_out"), 6000, COLORS["sos_accent"]),
        ]
        text, duration, color = phases[self.breathing_phase % 3]
        self.lbl_breath_instruction.configure(text=text, text_color=color)
        self.breathing_phase += 1
        self.breathing_after_id = self.after(duration, self._run_breathing_cycle)

    # =========================================================================
    # ВКЛАДКА 4: ЛЕСТНИЦА ЭКСПОЗИЦИИ (ERP)
    # =========================================================================
    def _create_erp_tab(self) -> ctk.CTkFrame:
        frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        frame.grid_columnconfigure(0, weight=7)
        frame.grid_columnconfigure(1, weight=4)
        frame.grid_rowconfigure(1, weight=1)

        top_bar = ctk.CTkFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        top_bar.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 14))

        ctk.CTkLabel(
            top_bar,
            text=self.t("erp_header_title"),
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=20, pady=(14, 4))

        ctk.CTkLabel(
            top_bar,
            text=self.t("erp_header_sub"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
            anchor="w",
            justify="left",
            wraplength=980,
        ).pack(fill="x", padx=20, pady=(0, 14))

        self.erp_scroll = ctk.CTkScrollableFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        self.erp_scroll.grid(row=1, column=0, sticky="nsew", padx=(0, 10))
        self.erp_scroll.grid_columnconfigure(0, weight=1)

        add_panel = ctk.CTkFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        add_panel.grid(row=1, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(
            add_panel,
            text=self.t("erp_add_title"),
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=18, pady=(18, 8))

        ctk.CTkLabel(
            add_panel,
            text=self.t("erp_add_f1"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=18, pady=(4, 4))

        self.entry_erp_title = ctk.CTkEntry(
            add_panel,
            placeholder_text=self.t("erp_add_f1_ph"),
            height=36,
        )
        self.entry_erp_title.pack(fill="x", padx=18, pady=(0, 10))

        ctk.CTkLabel(
            add_panel,
            text=self.t("erp_add_f2"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=18, pady=(0, 4))

        self.txt_erp_desc = ctk.CTkTextbox(add_panel, height=85, corner_radius=8)
        self.txt_erp_desc.pack(fill="x", padx=18, pady=(0, 10))

        self.lbl_erp_suds = ctk.CTkLabel(
            add_panel,
            text=self.t("erp_add_suds", val=50),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["sos_accent"],
            anchor="w",
        )
        self.lbl_erp_suds.pack(fill="x", padx=18, pady=(0, 4))

        self.slider_erp_suds = ctk.CTkSlider(
            add_panel,
            from_=10,
            to=100,
            number_of_steps=18,
            button_color=COLORS["sos_accent"],
            progress_color=COLORS["sos_accent"],
            command=lambda v: self.lbl_erp_suds.configure(
                text=self.t("erp_add_suds", val=int(v))
            ),
        )
        self.slider_erp_suds.set(50)
        self.slider_erp_suds.pack(fill="x", padx=18, pady=(0, 16))

        ctk.CTkButton(
            add_panel,
            text=self.t("btn_erp_add"),
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            height=42,
            command=self._add_custom_erp_step,
        ).pack(fill="x", padx=18, pady=(0, 16))

        rules_box = ctk.CTkFrame(add_panel, fg_color=COLORS["bg_card_alt"], corner_radius=12)
        rules_box.pack(fill="x", padx=18, pady=(4, 18))

        ctk.CTkLabel(
            rules_box,
            text=self.t("erp_rules_title"),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["primary"],
            anchor="w",
        ).pack(fill="x", padx=12, pady=(10, 4))

        ctk.CTkLabel(
            rules_box,
            text=self.t("erp_rules_body"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
            justify="left",
            anchor="w",
            wraplength=310,
        ).pack(fill="x", padx=12, pady=(0, 12))

        return frame

    def refresh_erp_ladder(self) -> None:
        for child in self.erp_scroll.winfo_children():
            child.destroy()

        steps = self.db.get_erp_steps()
        st_mastered = self.t("status_mastered")
        st_in_prog = self.t("status_in_progress")
        st_pending = self.t("status_pending")

        for idx, step in enumerate(steps, start=1):
            card = ctk.CTkFrame(
                self.erp_scroll,
                fg_color=COLORS["bg_card_alt"],
                corner_radius=12,
                border_width=1,
                border_color=COLORS["border"],
            )
            card.pack(fill="x", padx=10, pady=6)

            header = ctk.CTkFrame(card, fg_color="transparent")
            header.pack(fill="x", padx=14, pady=(12, 4))

            status = step["status"]
            if status in ("Освоено", "Mastered"):
                s_bg, s_fg = COLORS["badge_success"], COLORS["badge_success_text"]
                disp_st = st_mastered
            elif status in ("В работе", "In Progress"):
                s_bg, s_fg = COLORS["badge_warn"], COLORS["badge_warn_text"]
                disp_st = st_in_prog
            else:
                s_bg, s_fg = COLORS["bg_card"], COLORS["text_muted"]
                disp_st = st_pending

            ctk.CTkLabel(
                header,
                text=self.t("erp_step_hdr", idx=idx, t=step["target_suds"], c=step["current_suds"]),
                font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
                text_color=COLORS["primary"],
            ).pack(side="left")

            ctk.CTkLabel(
                header,
                text=self.t("erp_status_badge", st=disp_st, cnt=step["completions"]),
                font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
                fg_color=s_bg,
                text_color=s_fg,
                corner_radius=6,
            ).pack(side="right")

            ctk.CTkLabel(
                card,
                text=step["title"],
                font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
                text_color=COLORS["text_main"],
                anchor="w",
                justify="left",
                wraplength=580,
            ).pack(fill="x", padx=14, pady=(2, 4))

            ctk.CTkLabel(
                card,
                text=step["description"],
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color=COLORS["text_muted"],
                anchor="w",
                justify="left",
                wraplength=580,
            ).pack(fill="x", padx=14, pady=(0, 10))

            actions = ctk.CTkFrame(card, fg_color="transparent")
            actions.pack(fill="x", padx=14, pady=(0, 12))

            ctk.CTkButton(
                actions,
                text=self.t("btn_erp_log"),
                height=32,
                fg_color=COLORS["primary"],
                hover_color=COLORS["primary_hover"],
                font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
                command=lambda s=step: self._open_erp_practice_modal(s),
            ).pack(side="left", padx=(0, 8))

            next_status = st_mastered if disp_st != st_mastered else st_in_prog
            ctk.CTkButton(
                actions,
                text=self.t("btn_erp_toggle_st", st=next_status),
                height=32,
                fg_color=COLORS["bg_card"],
                hover_color=COLORS["border"],
                text_color=COLORS["text_main"],
                font=ctk.CTkFont(family="Segoe UI", size=12),
                command=lambda sid=step["id"], ns=next_status: self._change_erp_status(sid, ns),
            ).pack(side="left")

            ctk.CTkButton(
                actions,
                text=self.t("btn_delete_short"),
                width=70,
                height=32,
                fg_color="transparent",
                hover_color=COLORS["badge_Neutral"],
                text_color=COLORS["text_muted"],
                font=ctk.CTkFont(family="Segoe UI", size=11),
                command=lambda sid=step["id"]: self._delete_erp_step(sid),
            ).pack(side="right")

    def _add_custom_erp_step(self) -> None:
        title = self.entry_erp_title.get().strip()
        desc = self.txt_erp_desc.get("1.0", "end").strip()
        if not title:
            messagebox.showwarning(self.t("warn_fill_title"), self.t("warn_fill_msg"))
            return
        suds = int(self.slider_erp_suds.get())
        def_desc = (
            "Face the trigger and refrain from performing the protective compulsion."
            if self.lang == "en"
            else "Выполнить контакт с триггером и воздержаться от защитного ритуала."
        )
        self.db.add_erp_step(
            title=title,
            description=desc or def_desc,
            target_suds=suds,
            lang=self.lang,
        )
        self.entry_erp_title.delete(0, "end")
        self.txt_erp_desc.delete("1.0", "end")
        self.refresh_erp_ladder()

    def _change_erp_status(self, step_id: int, status: str) -> None:
        self.db.update_erp_step_status(step_id, status)
        self.refresh_erp_ladder()

    def _delete_erp_step(self, step_id: int) -> None:
        if messagebox.askyesno(self.t("confirm_del_title"), self.t("confirm_del_msg")):
            self.db.delete_erp_step(step_id)
            self.refresh_erp_ladder()

    def _open_erp_practice_modal(self, step: dict) -> None:
        modal = ctk.CTkToplevel(self)
        modal.title(self.t("modal_erp_title"))
        modal.geometry("500x430")
        modal.transient(self)
        modal.grab_set()

        ctk.CTkLabel(
            modal,
            text=self.t("modal_erp_hdr", title=step["title"]),
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            wraplength=440,
            justify="left",
            anchor="w",
        ).pack(fill="x", padx=20, pady=(18, 12))

        lbl_peak = ctk.CTkLabel(
            modal,
            text=self.t("modal_erp_peak", val=step["current_suds"]),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            anchor="w",
        )
        lbl_peak.pack(fill="x", padx=20, pady=(4, 2))

        sl_peak = ctk.CTkSlider(
            modal,
            from_=0,
            to=100,
            number_of_steps=20,
            command=lambda v: lbl_peak.configure(text=self.t("modal_erp_peak", val=int(v))),
        )
        sl_peak.set(step["current_suds"])
        sl_peak.pack(fill="x", padx=20, pady=(0, 12))

        default_end = max(10, step["current_suds"] - 20)
        lbl_end = ctk.CTkLabel(
            modal,
            text=self.t("modal_erp_end", val=default_end),
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            anchor="w",
        )
        lbl_end.pack(fill="x", padx=20, pady=(4, 2))

        sl_end = ctk.CTkSlider(
            modal,
            from_=0,
            to=100,
            number_of_steps=20,
            command=lambda v: lbl_end.configure(text=self.t("modal_erp_end", val=int(v))),
        )
        sl_end.set(default_end)
        sl_end.pack(fill="x", padx=20, pady=(0, 12))

        dur_frame = ctk.CTkFrame(modal, fg_color="transparent")
        dur_frame.pack(fill="x", padx=20, pady=(0, 12))
        ctk.CTkLabel(dur_frame, text=self.t("modal_erp_dur")).pack(side="left")
        ent_dur = ctk.CTkEntry(dur_frame, width=80)
        ent_dur.insert(0, "15")
        ent_dur.pack(side="left", padx=10)

        ctk.CTkLabel(modal, text=self.t("modal_erp_notes"), anchor="w").pack(fill="x", padx=20)
        ent_notes = ctk.CTkEntry(
            modal,
            placeholder_text=self.t("modal_erp_notes_ph"),
        )
        ent_notes.pack(fill="x", padx=20, pady=(4, 18))

        def save_practice():
            try:
                d_mins = int(ent_dur.get().strip() or "15")
            except ValueError:
                d_mins = 15
            self.db.log_erp_practice(
                step_id=step["id"],
                suds_peak=int(sl_peak.get()),
                suds_end=int(sl_end.get()),
                duration_minutes=d_mins,
                notes=ent_notes.get(),
                lang=self.lang,
            )
            modal.destroy()
            self.refresh_erp_ladder()

        ctk.CTkButton(
            modal,
            text=self.t("btn_modal_save"),
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            command=save_practice,
        ).pack(fill="x", padx=20)

    # =========================================================================
    # ВКЛАДКА 5: ЛОВУШКИ ОКР (КОГНИТИВНЫЕ ИСКАЖЕНИЯ)
    # =========================================================================
    def _create_distortions_tab(self) -> ctk.CTkFrame:
        frame = ctk.CTkScrollableFrame(self.main_area, fg_color="transparent")
        frame.grid_columnconfigure((0, 1), weight=1)

        header_card = ctk.CTkFrame(
            frame,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=COLORS["border"],
        )
        header_card.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 14))

        ctk.CTkLabel(
            header_card,
            text=self.t("dist_header_title"),
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color=COLORS["text_main"],
            anchor="w",
        ).pack(fill="x", padx=20, pady=(14, 4))

        ctk.CTkLabel(
            header_card,
            text=self.t("dist_header_sub"),
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=COLORS["text_muted"],
            anchor="w",
            justify="left",
            wraplength=960,
        ).pack(fill="x", padx=20, pady=(0, 14))

        for idx, d in enumerate(COGNITIVE_DISTORTIONS_I18N[self.lang]):
            row = (idx // 2) + 1
            col = idx % 2
            card = ctk.CTkFrame(
                frame,
                fg_color=COLORS["bg_card"],
                corner_radius=14,
                border_width=1,
                border_color=COLORS["border"],
            )
            card.grid(
                row=row,
                column=col,
                sticky="nsew",
                padx=(0 if col == 0 else 8, 8 if col == 0 else 0),
                pady=8,
            )

            ctk.CTkLabel(
                card,
                text=f"🔍 {d['title']}",
                font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
                text_color=COLORS["primary"],
                anchor="w",
            ).pack(fill="x", padx=18, pady=(16, 6))

            ctk.CTkLabel(
                card,
                text=d["description"],
                font=ctk.CTkFont(family="Segoe UI", size=13),
                text_color=COLORS["text_main"],
                justify="left",
                anchor="w",
                wraplength=460,
            ).pack(fill="x", padx=18, pady=(0, 10))

            ocd_box = ctk.CTkFrame(card, fg_color=COLORS["badge_Neutral"], corner_radius=10)
            ocd_box.pack(fill="x", padx=18, pady=(0, 8))

            ctk.CTkLabel(
                ocd_box,
                text=self.t("dist_ocd_says", ex=d["ocd_example"]),
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color=COLORS["badge_Neutral_text"],
                justify="left",
                anchor="w",
                wraplength=435,
            ).pack(fill="x", padx=12, pady=8)

            cbt_box = ctk.CTkFrame(card, fg_color=COLORS["badge_success"], corner_radius=10)
            cbt_box.pack(fill="x", padx=18, pady=(0, 16))

            ctk.CTkLabel(
                cbt_box,
                text=self.t("dist_cbt_says", resp=d["cbt_response"]),
                font=ctk.CTkFont(family="Segoe UI", size=12),
                text_color=COLORS["badge_success_text"],
                justify="left",
                anchor="w",
                wraplength=435,
            ).pack(fill="x", padx=12, pady=8)

        return frame


if __name__ == "__main__":
    app = OCDTherapyApp()
    app.mainloop()
