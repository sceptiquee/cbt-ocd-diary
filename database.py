# -*- coding: utf-8 -*-
"""
Локальная база данных SQLite для КПТ-дневника ОКР.
Все данные хранятся исключительно на устройстве пользователя в файле ocd_diary.db.
Поддержка русского (ru) и английского (en) языков.
"""

import os
import sqlite3
import sys
from datetime import datetime
from typing import Any

from cbt_content import DEFAULT_ERP_LADDER_I18N


def _get_app_dir() -> str:
    """Возвращает папку, где лежит .exe файл (или скрипт .py), чтобы база всегда хранилась рядом."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


DB_PATH = os.path.join(_get_app_dir(), "ocd_diary.db")


class DiaryDatabase:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            cur = conn.cursor()

            # 0. Таблица настроек приложения (язык, тема)
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS app_settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
                """
            )

            # 1. Таблица записей дневника КПТ / ERP
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS diary_entries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    trigger_text TEXT NOT NULL,
                    obsession_thought TEXT NOT NULL,
                    anxiety_before INTEGER NOT NULL,
                    distortions TEXT NOT NULL,
                    compulsion_urge TEXT NOT NULL,
                    erp_outcome TEXT NOT NULL,
                    delay_minutes INTEGER DEFAULT 0,
                    cbt_response TEXT NOT NULL,
                    anxiety_after INTEGER NOT NULL
                )
                """
            )

            # 2. Таблица сессий SOS-таймера («Серфинг тревоги»)
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS sos_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    urge_description TEXT NOT NULL,
                    duration_seconds INTEGER NOT NULL,
                    anxiety_start INTEGER NOT NULL,
                    anxiety_end INTEGER NOT NULL,
                    resisted INTEGER NOT NULL,
                    notes TEXT DEFAULT ''
                )
                """
            )

            # 3. Таблица лестницы экспозиции (ERP)
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS erp_steps (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    step_order INTEGER NOT NULL,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    target_suds INTEGER NOT NULL,
                    current_suds INTEGER NOT NULL,
                    completions INTEGER DEFAULT 0,
                    status TEXT NOT NULL
                )
                """
            )

            # 4. История тренировок по шагам ERP
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS erp_practice_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    step_id INTEGER NOT NULL,
                    created_at TEXT NOT NULL,
                    suds_peak INTEGER NOT NULL,
                    suds_end INTEGER NOT NULL,
                    duration_minutes INTEGER NOT NULL,
                    notes TEXT DEFAULT '',
                    FOREIGN KEY(step_id) REFERENCES erp_steps(id) ON DELETE CASCADE
                )
                """
            )

            # Предзаполнение лестницы ERP для страха заражения, если она пуста
            cur.execute("SELECT COUNT(*) as cnt FROM erp_steps")
            if cur.fetchone()["cnt"] == 0:
                lang = self.get_setting("lang", "ru")
                for item in DEFAULT_ERP_LADDER_I18N.get(lang, DEFAULT_ERP_LADDER_I18N["ru"]):
                    cur.execute(
                        """
                        INSERT INTO erp_steps (
                            step_order, title, description, target_suds, current_suds, completions, status
                        ) VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            item["step_order"],
                            item["title"],
                            item["description"],
                            item["target_suds"],
                            item["current_suds"],
                            item["completions"],
                            item["status"],
                        ),
                    )

            conn.commit()

    # -------------------- НАСТРОЙКИ (ЯЗЫК И ТЕМА) --------------------

    def get_setting(self, key: str, default: str = "") -> str:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT value FROM app_settings WHERE key = ?", (key,))
            row = cur.fetchone()
            return row["value"] if row else default

    def set_setting(self, key: str, value: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO app_settings (key, value) VALUES (?, ?)",
                (key, value),
            )
            conn.commit()

    def translate_default_erp_steps(self, target_lang: str) -> None:
        """
        Переводит стандартные шаги лестницы ERP и их статусы при переключении языка RU <-> EN.
        Пользовательские шаги остаются нетронутыми (переводится только их статус).
        """
        ru_steps = {s["title"]: s for s in DEFAULT_ERP_LADDER_I18N["ru"]}
        en_steps = {s["title"]: s for s in DEFAULT_ERP_LADDER_I18N["en"]}
        ru_by_order = {s["step_order"]: s for s in DEFAULT_ERP_LADDER_I18N["ru"]}
        en_by_order = {s["step_order"]: s for s in DEFAULT_ERP_LADDER_I18N["en"]}

        status_map_to_en = {
            "Освоено": "Mastered",
            "В работе": "In Progress",
            "Ожидает": "Pending",
        }
        status_map_to_ru = {v: k for k, v in status_map_to_en.items()}

        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT id, step_order, title, description, status FROM erp_steps")
            rows = cur.fetchall()
            for r in rows:
                new_title = r["title"]
                new_desc = r["description"]
                new_status = r["status"]

                if target_lang == "en":
                    new_status = status_map_to_en.get(new_status, new_status)
                    if r["title"] in ru_steps:
                        order = ru_steps[r["title"]]["step_order"]
                        if order in en_by_order:
                            new_title = en_by_order[order]["title"]
                            new_desc = en_by_order[order]["description"]
                else:
                    new_status = status_map_to_ru.get(new_status, new_status)
                    if r["title"] in en_steps:
                        order = en_steps[r["title"]]["step_order"]
                        if order in ru_by_order:
                            new_title = ru_by_order[order]["title"]
                            new_desc = ru_by_order[order]["description"]

                cur.execute(
                    "UPDATE erp_steps SET title = ?, description = ?, status = ? WHERE id = ?",
                    (new_title, new_desc, new_status, r["id"]),
                )
            conn.commit()

    # -------------------- ДНЕВНИК КПТ / ERP --------------------

    def add_diary_entry(
        self,
        trigger_text: str,
        obsession_thought: str,
        anxiety_before: int,
        distortions: list[str],
        compulsion_urge: str,
        erp_outcome: str,
        delay_minutes: int,
        cbt_response: str,
        anxiety_after: int,
        lang: str = "ru",
    ) -> int:
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
        none_lbl = "Not specified" if lang == "en" else "Не указано"
        distortions_str = ", ".join(distortions) if distortions else none_lbl
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO diary_entries (
                    created_at, trigger_text, obsession_thought, anxiety_before,
                    distortions, compulsion_urge, erp_outcome, delay_minutes,
                    cbt_response, anxiety_after
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    now_str,
                    trigger_text.strip(),
                    obsession_thought.strip(),
                    int(anxiety_before),
                    distortions_str,
                    compulsion_urge.strip(),
                    erp_outcome,
                    int(delay_minutes),
                    cbt_response.strip(),
                    int(anxiety_after),
                ),
            )
            conn.commit()
            return int(cur.lastrowid)

    def get_diary_entries(self, search_query: str = "") -> list[dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            if search_query.strip():
                q = f"%{search_query.strip()}%"
                cur.execute(
                    """
                    SELECT * FROM diary_entries
                    WHERE trigger_text LIKE ? OR obsession_thought LIKE ? OR cbt_response LIKE ? OR distortions LIKE ?
                    ORDER BY id DESC
                    """,
                    (q, q, q, q),
                )
            else:
                cur.execute("SELECT * FROM diary_entries ORDER BY id DESC")
            return [dict(row) for row in cur.fetchall()]

    def delete_diary_entry(self, entry_id: int) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM diary_entries WHERE id = ?", (entry_id,))
            conn.commit()

    # -------------------- SOS-ТАЙМЕР ОТСРОЧКИ РИТУАЛА --------------------

    def add_sos_session(
        self,
        urge_description: str,
        duration_seconds: int,
        anxiety_start: int,
        anxiety_end: int,
        resisted: bool,
        notes: str = "",
    ) -> int:
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO sos_sessions (
                    created_at, urge_description, duration_seconds,
                    anxiety_start, anxiety_end, resisted, notes
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    now_str,
                    urge_description.strip() or "Urge to perform ritual",
                    int(duration_seconds),
                    int(anxiety_start),
                    int(anxiety_end),
                    1 if resisted else 0,
                    notes.strip(),
                ),
            )
            conn.commit()
            return int(cur.lastrowid)

    def get_sos_sessions(self, limit: int = 30) -> list[dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM sos_sessions ORDER BY id DESC LIMIT ?", (limit,))
            return [dict(row) for row in cur.fetchall()]

    # -------------------- ЛЕСТНИЦА ЭКСПОЗИЦИИ (ERP) --------------------

    def get_erp_steps(self) -> list[dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM erp_steps ORDER BY target_suds ASC, step_order ASC, id ASC")
            return [dict(row) for row in cur.fetchall()]

    def add_erp_step(self, title: str, description: str, target_suds: int, lang: str = "ru") -> int:
        init_status = "In Progress" if lang == "en" else "В работе"
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT COALESCE(MAX(step_order), 0) + 1 AS next_order FROM erp_steps")
            next_order = cur.fetchone()["next_order"]
            cur.execute(
                """
                INSERT INTO erp_steps (
                    step_order, title, description, target_suds, current_suds, completions, status
                ) VALUES (?, ?, ?, ?, ?, 0, ?)
                """,
                (next_order, title.strip(), description.strip(), int(target_suds), int(target_suds), init_status),
            )
            conn.commit()
            return int(cur.lastrowid)

    def log_erp_practice(
        self,
        step_id: int,
        suds_peak: int,
        suds_end: int,
        duration_minutes: int,
        notes: str = "",
        lang: str = "ru",
    ) -> None:
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
        mastered_lbl = "Mastered" if lang == "en" else "Освоено"
        in_prog_lbl = "In Progress" if lang == "en" else "В работе"
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO erp_practice_logs (
                    step_id, created_at, suds_peak, suds_end, duration_minutes, notes
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (step_id, now_str, int(suds_peak), int(suds_end), int(duration_minutes), notes.strip()),
            )
            cur.execute("SELECT completions, status FROM erp_steps WHERE id = ?", (step_id,))
            row = cur.fetchone()
            if row:
                new_completions = int(row["completions"]) + 1
                new_status = mastered_lbl if (suds_end <= 25 and new_completions >= 3) else in_prog_lbl
                cur.execute(
                    """
                    UPDATE erp_steps
                    SET current_suds = ?, completions = ?, status = ?
                    WHERE id = ?
                    """,
                    (int(suds_end), new_completions, new_status, step_id),
                )
            conn.commit()

    def update_erp_step_status(self, step_id: int, status: str) -> None:
        with self._connect() as conn:
            conn.execute("UPDATE erp_steps SET status = ? WHERE id = ?", (status, step_id))
            conn.commit()

    def delete_erp_step(self, step_id: int) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM erp_steps WHERE id = ?", (step_id,))
            conn.commit()

    # -------------------- СТАТИСТИКА И АНАЛИТИКА --------------------

    def get_dashboard_stats(self) -> dict[str, Any]:
        with self._connect() as conn:
            cur = conn.cursor()

            cur.execute("SELECT COUNT(*) as total FROM diary_entries")
            total_entries = cur.fetchone()["total"]

            cur.execute(
                """
                SELECT
                    COUNT(*) as total,
                    SUM(CASE WHEN erp_outcome IN ('Удержался от ритуала', 'Resisted ritual') THEN 1 ELSE 0 END) as resisted_full,
                    SUM(CASE WHEN erp_outcome IN ('Отсрочил / Сократил ритуал', 'Delayed / Reduced ritual') THEN 1 ELSE 0 END) as resisted_partial,
                    AVG(anxiety_before) as avg_before,
                    AVG(anxiety_after) as avg_after
                FROM diary_entries
                """
            )
            row = cur.fetchone()
            resisted_full = row["resisted_full"] or 0
            resisted_partial = row["resisted_partial"] or 0
            avg_before = round(row["avg_before"], 1) if row["avg_before"] is not None else 0.0
            avg_after = round(row["avg_after"], 1) if row["avg_after"] is not None else 0.0

            cur.execute(
                """
                SELECT COUNT(*) as sos_count,
                       SUM(CASE WHEN resisted = 1 THEN 1 ELSE 0 END) as sos_resisted,
                       SUM(duration_seconds) as total_seconds
                FROM sos_sessions
                """
            )
            sos_row = cur.fetchone()
            sos_count = sos_row["sos_count"] or 0
            sos_resisted = sos_row["sos_resisted"] or 0
            total_sos_minutes = round((sos_row["total_seconds"] or 0) / 60)

            cur.execute(
                """
                SELECT
                    COUNT(*) as total_steps,
                    SUM(CASE WHEN status IN ('Освоено', 'Mastered') THEN 1 ELSE 0 END) as mastered_steps,
                    SUM(completions) as total_erp_practices
                FROM erp_steps
                """
            )
            erp_row = cur.fetchone()

            cur.execute(
                """
                SELECT id, created_at, anxiety_before, anxiety_after, erp_outcome
                FROM diary_entries
                ORDER BY id DESC
                LIMIT 15
                """
            )
            recent_chart_data = list(reversed([dict(r) for r in cur.fetchall()]))

            success_rate = 0
            if total_entries > 0:
                success_rate = round(((resisted_full + 0.5 * resisted_partial) / total_entries) * 100)

            return {
                "total_entries": total_entries,
                "resisted_full": resisted_full,
                "resisted_partial": resisted_partial,
                "success_rate": success_rate,
                "avg_before": avg_before,
                "avg_after": avg_after,
                "sos_count": sos_count,
                "sos_resisted": sos_resisted,
                "total_sos_minutes": total_sos_minutes,
                "total_steps": erp_row["total_steps"] or 0,
                "mastered_steps": erp_row["mastered_steps"] or 0,
                "total_erp_practices": erp_row["total_erp_practices"] or 0,
                "chart_data": recent_chart_data,
            }

    def export_report_to_file(self, filepath: str, lang: str = "ru") -> None:
        entries = self.get_diary_entries()
        stats = self.get_dashboard_stats()
        erp_steps = self.get_erp_steps()

        if lang == "en":
            lines = [
                "======================================================================",
                "            CBT & ERP OCD THERAPY JOURNAL (PROGRESS REPORT)           ",
                "======================================================================",
                f"Report generated at: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
                "",
                "--- SUMMARY STATISTICS ---",
                f"Total CBT journal entries: {stats['total_entries']}",
                f"Resisted ritual completely: {stats['resisted_full']}",
                f"Delayed or reduced ritual: {stats['resisted_partial']}",
                f"ERP Freedom Index: {stats['success_rate']}%",
                f"Average anxiety BEFORE: {stats['avg_before']}% -> AFTER: {stats['avg_after']}%",
                f"SOS Anxiety Surfing sessions: {stats['sos_count']} ({stats['total_sos_minutes']} min total)",
                f"Completed ERP exposure practices: {stats['total_erp_practices']} (Mastered steps: {stats['mastered_steps']}/{stats['total_steps']})",
                "",
                "--- ERP EXPOSURE LADDER ---",
            ]
            for s in erp_steps:
                lines.append(
                    f"[{s['status']}] Step: {s['title']} | Initial fear: {s['target_suds']}% -> Current: {s['current_suds']}% | Repetitions: {s['completions']}"
                )
            lines.append("")
            lines.append("--- CBT THOUGHT JOURNAL ENTRIES ---")
            if not entries:
                lines.append("No entries yet.")
            else:
                for e in entries:
                    lines.extend(
                        [
                            "----------------------------------------------------------------------",
                            f"Date: {e['created_at']} | ERP Outcome: {e['erp_outcome']} (Delay: {e['delay_minutes']} min)",
                            f"Anxiety BEFORE: {e['anxiety_before']}% -> Anxiety AFTER: {e['anxiety_after']}%",
                            f"Situation / Trigger: {e['trigger_text']}",
                            f"Intrusive Thought (OCD): {e['obsession_thought']}",
                            f"Cognitive Distortions: {e['distortions']}",
                            f"Urged Compulsion: {e['compulsion_urge']}",
                            f"Healthy CBT Response: {e['cbt_response']}",
                        ]
                    )
        else:
            lines = [
                "======================================================================",
                "        ДНЕВНИК КПТ И ERP ТЕРАПИИ ПРИ ОКР (ОТЧЕТ О ПРОГРЕССЕ)         ",
                "======================================================================",
                f"Дата формирования отчета: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
                "",
                "--- СВОДНАЯ СТАТИСТИКА ---",
                f"Всего записей в дневнике КПТ: {stats['total_entries']}",
                f"Удержался от ритуала полностью: {stats['resisted_full']}",
                f"Отсрочил или сократил ритуал: {stats['resisted_partial']}",
                f"Индекс ERP-устойчивости: {stats['success_rate']}%",
                f"Средний уровень тревоги ДО: {stats['avg_before']}% -> ПОСЛЕ: {stats['avg_after']}%",
                f"Сессий SOS-таймера («Серфинг тревоги»): {stats['sos_count']} ({stats['total_sos_minutes']} мин выдержки)",
                f"Выполнено тренировок экспозиции (ERP): {stats['total_erp_practices']} (Освоено шагов: {stats['mastered_steps']}/{stats['total_steps']})",
                "",
                "--- ЛЕСТНИЦА ЭКСПОЗИЦИИ (ERP) ---",
            ]
            for s in erp_steps:
                lines.append(
                    f"[{s['status']}] Шаг: {s['title']} | Начальная тревога: {s['target_suds']}% -> Текущая: {s['current_suds']}% | Повторений: {s['completions']}"
                )
            lines.append("")
            lines.append("--- ЗАПИСИ ДНЕВНИКА КПТ ---")
            if not entries:
                lines.append("Записей пока нет.")
            else:
                for e in entries:
                    lines.extend(
                        [
                            "----------------------------------------------------------------------",
                            f"Дата: {e['created_at']} | Результат ERP: {e['erp_outcome']} (Отсрочка: {e['delay_minutes']} мин)",
                            f"Тревога ДО: {e['anxiety_before']}% -> Тревога ПОСЛЕ: {e['anxiety_after']}%",
                            f"Ситуация / Триггер: {e['trigger_text']}",
                            f"Навязчивая мысль (ОКР): {e['obsession_thought']}",
                            f"Ловушки мышления: {e['distortions']}",
                            f"Желаемый ритуал (компульсия): {e['compulsion_urge']}",
                            f"Здоровый КПТ-ответ: {e['cbt_response']}",
                        ]
                    )

        with open(filepath, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
