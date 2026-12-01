<div align="center">
  <img src="app_icon_preview.png" alt="Calm Step Icon" width="128" height="128" />
  <h1>🌿 Спокойный шаг / Calm Step</h1>
  <p><b>Дневник КПТ и ERP терапии при ОКР (страх заражения и контаминации)</b><br/>
  <b>CBT & ERP Therapy Desktop Journal for Contamination OCD</b></p>
  <p>
    <img src="https://img.shields.io/badge/Platform-Windows-2E6B4E?style=flat-square" alt="Windows" />
    <img src="https://img.shields.io/badge/Python-3.10%2B-3B6E8C?style=flat-square" alt="Python" />
    <img src="https://img.shields.io/badge/Language-RU%20%7C%20EN-52946E?style=flat-square" alt="Languages" />
    <img src="https://img.shields.io/badge/License-MIT-437A5B?style=flat-square" alt="License" />
    <a href="https://www.donationalerts.com/r/takemegaming">
      <img src="https://img.shields.io/badge/❤️_Поддержать_проект-DonationAlerts-F57C00?style=flat-square" alt="Donate" />
    </a>
  </p>
</div>

---

## 🇷🇺 О проекте (Русский)

**«Спокойный шаг» (Calm Step)** — это бесплатное автономное десктопное приложение для самопомощи и поддержки когнитивно-поведенческой терапии (**КПТ**) и метода экспозиции и предотвращения реакций (**ERP**) при обсессивно-компульсивном расстройстве (**ОКР**), ориентированное на работу со страхом заражения, микробов и болезней.

Главный терапевтический принцип приложения — **не давать ложных заверений** (которые только усиливают цикл ОКР), а помогать тренировать **толерантность к неопределенности**, отслеживать триггеры, откладывать ритуалы и наглядно видеть естественный спад тревоги (**габитуацию**).

### ✨ Основные возможности:
1. **🌊 Серфинг тревоги (SOS-таймер отсрочки ритуала):**
   * Таймер на 5, 10, 15, 20 или 30 минут, помогающий переждать пик желания помыть руки, воспользоваться антисептиком или проверить чистоту.
   * Построение **живого графика кривой тревоги** в реальном времени.
   * Карточки экстренной КПТ-опоры и дыхательный тренажер по ритму `4–4–6`.
2. **📓 Дневник КПТ / ERP (СМЭР-разбор):**
   * Запись триггера, навязчивой мысли, уровня тревоги ДО и ПОСЛЕ (0–100%), желаемой компульсии и выбора ERP (*Удержался / Отсрочил / Выполнил*).
   * Отметка когнитивных искажений и **встроенный помощник формирования рационального КПТ-ответа**.
3. **🪜 Лестница экспозиции (ERP):**
   * Пошаговая иерархия страхов от 25% до 85% с предзаполненными шаблонами для страха заражения и возможностью добавлять свои ступени.
   * Журнал тренировок каждой ступени с отслеживанием снижения тревоги (SUDS).
4. **🧠 Справочник ловушек ОКР (Когнитивные искажения):**
   * Разбор 6 ключевых искажений при страхе заражения (*Переоценка угрозы, Непереносимость неопределенности, Эмоциональное обоснование «чувство грязи», Магическое заражение по цепочке, Катастрофизация, Гиперответственность*).
5. **📊 Обзор, графики прогресса и экспорт отчета:**
   * Наглядный график снижения тревоги, индекс ERP-свободы и экспорт текстового отчета `.txt` для себя или психотерапевта.
6. **🔒 100% Приватность и мультиязычность:**
   * Работает полностью офлайн. Все записи хранятся только локально на устройстве пользователя в базе SQLite (`ocd_diary.db`).
   * Мгновенное переключение языка внутри приложения (**Русский / English**) и темы оформления (**Тёмная / Светлая**).

### 🚀 Как запустить
* **Вариант 1 (Без установки Python):** Скачайте готовый файл **`CalmStep_CBT_Diary.exe`** (из раздела Releases или репозитория) и запустите его на любом ПК с Windows. При первом запуске программа сама создаст чистую локальную базу данных `ocd_diary.db` рядом с собой.
* **Вариант 2 (Из исходного кода Python):**
  ```bash
  pip install -r requirements.txt
  python main.py
  ```

---

## 🇬🇧 About the Project (English)

**Calm Step** is a free, offline desktop application designed to support Cognitive Behavioral Therapy (**CBT**) and Exposure and Response Prevention (**ERP**) for Obsessive-Compulsive Disorder (**OCD**), with a dedicated focus on contamination and germ fears.

Built around evidence-based ERP principles, the app avoids reassurance-seeking traps and instead helps users build **tolerance for uncertainty**, delay compulsions, log triggers, and observe natural anxiety habituation.

### ✨ Key Features:
1. **🌊 Anxiety Surfing (SOS Ritual Delay Timer):**
   * 5, 10, 15, 20, or 30-minute delay timer for moments when you feel urged to wash, sanitize, or check.
   * **Real-time habituation curve** plotting as your anxiety peaks and naturally subsides.
   * Therapeutic CBT anchor cards and a `4–4–6` grounding breath guide.
2. **📓 CBT / ERP Thought Journal:**
   * Structured logging of triggers, intrusive thoughts, peak anxiety vs. post-reflection anxiety (0–100%), urged compulsions, and ERP outcomes (*Resisted / Delayed / Performed*).
   * Cognitive distortion tags and an **automated CBT response builder** focused on embracing uncertainty.
3. **🪜 ERP Exposure Ladder:**
   * Step-by-step exposure hierarchy (SUDS 10–100%) pre-loaded with contamination ERP steps, plus custom step creation and practice logging.
4. **🧠 OCD Cognitive Traps Reference:**
   * Side-by-side comparison of "What OCD says" vs. "Healthy CBT response" for 6 core contamination OCD distortions.
5. **📊 Dashboard, Analytics & Therapist Report Export:**
   * Visual chart of BEFORE/AFTER anxiety levels, ERP Freedom Index, and one-click `.txt` report export.
6. **🔒 100% Local & Bilingual:**
   * Completely offline — all data stays locally in `ocd_diary.db`.
   * Instant in-app switching between **English** and **Russian**, plus **Dark** and **Light** therapeutic themes.

### 🚀 How to Run
* **Option 1 (Standalone Windows Executable):** Download and run **`CalmStep_CBT_Diary.exe`**. No Python installation required.
* **Option 2 (From Python Source):**
  ```bash
  pip install -r requirements.txt
  python main.py
  ```

---

## ☕ Поддержать автора / Support the Author

Если это приложение помогло вам в терапии и борьбе с тревогой, вы можете поддержать автора и поблагодарить его по ссылке:  
*If this app has helped you in your CBT/ERP journey, you can support and thank the author here:*

👉 **[☕ Поддержать через DonationAlerts / Donate via DonationAlerts](https://www.donationalerts.com/r/takemegaming)**

---

### ⚠️ Отказ от ответственности / Disclaimer
Приложение создано как инструмент самопомощи и ведения КПТ/ERP-дневника и не заменяет консультацию врача-психотерапевта или клинического психолога. / *This application is a self-help CBT/ERP journaling tool and is not a substitute for professional medical or psychological diagnosis and treatment.*
