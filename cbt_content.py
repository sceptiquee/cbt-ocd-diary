# -*- coding: utf-8 -*-
"""
Терапевтические материалы КПТ и ERP для работы с ОКР (страх заражения / контаминации).
Полная двуязычная поддержка: Русский (ru) и Английский (en).
"""

COGNITIVE_DISTORTIONS_I18N = {
    "ru": [
        {
            "id": "overestimation",
            "title": "Переоценка вероятности и угрозы",
            "short": "Переоценка угрозы",
            "description": (
                "Мозг с ОКР воспринимает малейший шанс заражения (даже 0.001%) как почти 100% неизбежность. "
                "Любой контакт с поверхностью кажется гарантированным путем к тяжелой болезни."
            ),
            "ocd_example": "«Я коснулся ручки в подъезде, а потом поправил куртку. Теперь на мне опасные вирусы, я точно заболею!»",
            "cbt_response": (
                "Наличие микробов в мире нормально, и моя иммунная система сталкивается с ними каждую секунду. "
                "То, что мой мозг рисует страшный сценарий, не делает его вероятным. Я различаю «возможно» и «вероятно»."
            ),
        },
        {
            "id": "intolerance_uncertainty",
            "title": "Непереносимость неопределенности",
            "short": "Непереносимость неопределенности",
            "description": (
                "Требование 100% гарантии безопасности и чистоты прямо сейчас. Пока нет абсолютной уверенности, "
                "ОКР заставляет перемывать руки, вспоминать, чего ты касался, или гуглить симптомы."
            ),
            "ocd_example": "«А вдруг я плохо промыл участок между пальцами? Мне нужно помыть еще раз, чтобы быть уверенным на 100%!»",
            "cbt_response": (
                "В жизни не существует 100% стерильности и 100% гарантий — и это нормально. Попытка получить абсолютную уверенность "
                "только кормит ОКР. Я выбираю принять эту неопределенность и идти дальше."
            ),
        },
        {
            "id": "emotional_reasoning",
            "title": "Эмоциональное обоснование («Чувство грязи»)",
            "short": "Эмоциональное обоснование",
            "description": (
                "Убеждение: «Если я чувствую тревогу, отвращение или ощущение нечистоты на коже — значит, я действительно "
                "загрязнен и нахожусь в реальной опасности»."
            ),
            "ocd_example": "«Мои руки всё ещё кажутся липкими и „грязными“, я прямо чувствую на них заразу!»",
            "cbt_response": (
                "Ощущение «грязи» и тревога — это просто ложная сработка моей нервной системы, а не детектор микробов. "
                "Чувства реальны, но они не являются доказательством опасности."
            ),
        },
        {
            "id": "chain_contamination",
            "title": "Магическое «заражение по цепочке»",
            "short": "Заражение по цепочке",
            "description": (
                "Ощущение, что «зараза» мгновенно и бесконечно передается от предмета к предмету в полной силе "
                "(улица -> куртка -> стул -> домашняя одежда -> телефон -> кровать) и никогда не исчезает сама."
            ),
            "ocd_example": "«На телефон попала пыль с улицы, я положил его на стол, а на стол положил локоть — теперь вся комната заражена!»",
            "cbt_response": (
                "Это правило выдумано ОКР, а не законами биологии. Обычная жизнь не требует операционной стерильности. "
                "Я не буду отслеживать «цепочки» касаний и протирать всё подряд."
            ),
        },
        {
            "id": "catastrophizing",
            "title": "Катастрофизация последствий",
            "short": "Катастрофизация",
            "description": (
                "Воображение мгновенно перескакивает к самому худшему, необратимому исходу, игнорируя способность "
                "организма и медицины справляться с обычными инфекциями."
            ),
            "ocd_example": "«Если я сейчас не обработаю руки антисептиком, я подхвачу неизлечимую инфекцию и моя жизнь разрушится».",
            "cbt_response": (
                "Мой мозг сейчас показывает мне фильм катастроф. Даже если человек сталкивается с микробами, "
                "в подавляющем большинстве случаев ничего страшного не происходит."
            ),
        },
        {
            "id": "hyper_responsibility",
            "title": "Гиперответственность",
            "short": "Гиперответственность",
            "description": (
                "Вера в то, что ты единолично отвечаешь за предотвращение любого малейшего риска для себя или близких, "
                "и что отказ от ритуала равен намеренному причинению вреда."
            ),
            "ocd_example": "«Если я не протру все покупки из магазина и кто-то заболеет — это будет полностью моя вина!»",
            "cbt_response": (
                "Отказ от ритуалов ОКР — это возвращение к нормальной здоровой жизни, а не халатность. "
                "Обычной базовой гигиены достаточно."
            ),
        },
    ],
    "en": [
        {
            "id": "overestimation",
            "title": "Overestimation of Threat",
            "short": "Overestimation of threat",
            "description": (
                "The OCD brain treats the tiniest chance of contamination (even 0.001%) as an almost 100% certainty. "
                "Any contact with a surface feels like a guaranteed path to severe illness."
            ),
            "ocd_example": "“I touched the hallway doorknob and then adjusted my jacket. Now dangerous viruses are on me, I will definitely get sick!”",
            "cbt_response": (
                "Germs are a normal part of the world, and my immune system handles them every second. "
                "Just because my brain imagines a scary scenario doesn't make it likely. I distinguish between 'possible' and 'probable'."
            ),
        },
        {
            "id": "intolerance_uncertainty",
            "title": "Intolerance of Uncertainty",
            "short": "Intolerance of uncertainty",
            "description": (
                "Demanding a 100% guarantee of safety and cleanliness right now. Until there is absolute certainty, "
                "OCD pushes you to re-wash hands, mentally review what you touched, or Google symptoms."
            ),
            "ocd_example": "“What if I didn't wash between my fingers thoroughly enough? I need to wash again to be 100% sure!”",
            "cbt_response": (
                "100% sterility and 100% guarantees do not exist in real life — and that is okay. Trying to achieve absolute certainty "
                "only feeds OCD. I choose to accept this uncertainty and move on."
            ),
        },
        {
            "id": "emotional_reasoning",
            "title": "Emotional Reasoning (“Feeling Dirty”)",
            "short": "Emotional reasoning",
            "description": (
                "Believing: “If I feel anxiety, disgust, or a sensation of contamination on my skin — it means I am truly "
                "contaminated and in real danger.”"
            ),
            "ocd_example": "“My hands still feel sticky and 'dirty', I can literally feel germs on them!”",
            "cbt_response": (
                "The feeling of 'dirtiness' and anxiety is just a false alarm from my nervous system, not a germ detector. "
                "Feelings are real, but they are not evidence of danger."
            ),
        },
        {
            "id": "chain_contamination",
            "title": "Magical “Chain Contamination”",
            "short": "Chain contamination",
            "description": (
                "Feeling that 'contamination' transfers instantly and endlessly from object to object at full strength "
                "(street -> jacket -> chair -> home clothes -> phone -> bed) and never fades away."
            ),
            "ocd_example": "“Street dust got on my phone, I put it on the desk, and rested my elbow there — now the whole room is contaminated!”",
            "cbt_response": (
                "This rule was invented by OCD, not by biology. Everyday life does not require operating-room sterility. "
                "I will not track 'chains' of contact or wipe everything down."
            ),
        },
        {
            "id": "catastrophizing",
            "title": "Catastrophizing Consequences",
            "short": "Catastrophizing",
            "description": (
                "Imagination immediately jumps to the worst, irreversible outcome while ignoring the ability "
                "of the human body and modern medicine to handle everyday microbes."
            ),
            "ocd_example": "“If I don't sanitize my hands right now, I'll catch an incurable infection and my life will be ruined.”",
            "cbt_response": (
                "My mind is showing me a disaster movie right now. Even when people encounter everyday germs, "
                "in the vast majority of cases nothing terrible happens."
            ),
        },
        {
            "id": "hyper_responsibility",
            "title": "Hyper-Responsibility",
            "short": "Hyper-responsibility",
            "description": (
                "Believing that you alone are responsible for preventing every tiny risk for yourself or loved ones, "
                "and that skipping an OCD ritual equals intentionally causing harm."
            ),
            "ocd_example": "“If I don't disinfect every grocery package and someone gets sick — it will be entirely my fault!”",
            "cbt_response": (
                "Refusing OCD rituals is returning to a normal healthy life, not negligence. "
                "Basic everyday hygiene is enough."
            ),
        },
    ],
}

COMMON_TRIGGERS_I18N = {
    "ru": [
        "Дверная ручка / кнопка лифта / поручень",
        "Общественное место / транспорт / магазин",
        "Деньги / банковская карта / посылка",
        "Смартфон / ключи / верхняя одежда с улицы",
        "Посещение туалета / ванной комнаты",
        "Случайное касание лица или еды",
        "Вид пятна, пыли, мусорного бака или грязи",
        "Человек рядом кашлянул / чихнул / выглядел больным",
        "Посещение поликлиники / аптеки / больницы",
        "Приготовление еды / сырые продукты",
        "Собственная навязчивая мысль / воспоминание о контакте",
    ],
    "en": [
        "Doorknob / elevator button / handrail",
        "Public place / transit / grocery store",
        "Cash / bank card / delivered package",
        "Smartphone / keys / outdoor jacket or clothes",
        "Using the restroom / bathroom",
        "Accidentally touching face or food",
        "Seeing a stain, dust, trash bin, or dirt",
        "Someone nearby coughed / sneezed / looked sick",
        "Visiting a clinic / pharmacy / hospital",
        "Cooking / handling raw food",
        "Intrusive thought / memory of past contact",
    ],
}

COMMON_COMPULSIONS_I18N = {
    "ru": [
        "Мытье рук (дольше обычного или повторное)",
        "Использование антисептика / влажных салфеток",
        "Протирание телефона, ручек, покупок, вещей",
        "Смена одежды / внеплановый душ",
        "Мысленное прокручивание: «Чего именно я касался?»",
        "Поиск симптомов и информации о болезнях в интернете",
        "Поиск заверений у близких («Как думаешь, это опасно?»)",
        "Избегание касаний (открывание дверей локтем/салфеткой)",
    ],
    "en": [
        "Washing hands (longer than usual or repetitively)",
        "Using hand sanitizer / antibacterial wipes",
        "Wiping phone, doorknobs, groceries, or items",
        "Changing clothes / taking an unplanned shower",
        "Mental review: “What exactly did I touch?”",
        "Googling symptoms and disease survival times",
        "Seeking reassurance from loved ones (“Is this safe?”)",
        "Avoidance (opening doors with elbow or tissue)",
    ],
}

SOS_CARDS_I18N = {
    "ru": [
        {
            "title": "1. Назови вещи своими именами",
            "text": (
                "Сейчас сработала не реальная опасность, а ложная сигнализация ОКР. "
                "Скажи себе: «Это не факт заражения. Это симптом ОКР и волна тревоги. "
                "Мне не нужно прямо сейчас её чинить или смывать»."
            ),
        },
        {
            "title": "2. Что произойдет, если ты выполнишь ритуал?",
            "text": (
                "Если помыть руки или протереть вещь прямо сейчас — тревога упадет на 5 минут, "
                "но мозг получит сигнал: «Опасность была реальной! В следующий раз тревожься ещё сильнее!». "
                "Отказ от ритуала разрывает этот замкнутый круг."
            ),
        },
        {
            "title": "3. Закон волны тревоги (Габитуация)",
            "text": (
                "Тревога физиологически не может расти бесконечно. У неё всегда есть пик, после которого "
                "нервная система сама начинает снижать напряжение — даже если ты НЕ помоешь руки и НЕ проверишь. "
                "Просто наблюдай за волной, как серфер."
            ),
        },
        {
            "title": "4. Тренировка принятия неопределенности",
            "text": (
                "Не пытайся доказать своему ОКР, что микробов 0%. Наоборот, ответь ему спокойно: "
                "«Может быть, там что-то было, а может и нет. Я согласен не знать наверняка и продолжить заниматься своими делами»."
            ),
        },
        {
            "title": "5. Правило отсрочки на 15 минут",
            "text": (
                "Тебе не нужно бороться с мыслью. Позволь ей просто фонить, как радио в соседней комнате. "
                "Твоя единственная задача на время таймера — не выполнять действие (ритуал). Руки и тело в безопасности."
            ),
        },
    ],
    "en": [
        {
            "title": "1. Call It What It Is",
            "text": (
                "What just triggered is not real danger, but an OCD false alarm. "
                "Tell yourself: “This is not a contamination fact. This is an OCD symptom and a wave of anxiety. "
                "I do not need to fix it or wash it away right now.”"
            ),
        },
        {
            "title": "2. What Happens If You Do the Ritual?",
            "text": (
                "If you wash your hands or wipe the object right now, anxiety drops for 5 minutes, "
                "but your brain learns: “The danger was real! Next time sound the alarm even louder!”. "
                "Resisting the ritual breaks this vicious cycle."
            ),
        },
        {
            "title": "3. The Anxiety Wave Law (Habituation)",
            "text": (
                "Physiologically, anxiety cannot climb forever. It always reaches a peak, after which "
                "your nervous system naturally lowers tension on its own — even if you do NOT wash or check. "
                "Just ride the wave like a surfer."
            ),
        },
        {
            "title": "4. Practicing Uncertainty Tolerance",
            "text": (
                "Don't try to prove to OCD that there are 0% germs. Instead, answer calmly: "
                "“Maybe there was something there, maybe not. I am willing to not know for sure and get back to my life.”"
            ),
        },
        {
            "title": "5. The 15-Minute Delay Rule",
            "text": (
                "You don't have to fight the intrusive thought. Let it play in the background like a radio in another room. "
                "Your only job while the timer runs is not performing the physical compulsion."
            ),
        },
    ],
}

DEFAULT_ERP_LADDER_I18N = {
    "ru": [
        {
            "step_order": 1,
            "title": "Не протирать смартфон и ключи после возвращения домой",
            "description": "Прийти с улицы, вымыть руки один раз обычным способом (до 20 секунд) и пользоваться телефоном без обработки спиртом/салфетками.",
            "target_suds": 25,
            "current_suds": 25,
            "completions": 0,
            "status": "В работе",
        },
        {
            "step_order": 2,
            "title": "Положить покупки из магазина на стол без мытья упаковок",
            "description": "Разобрать пакет из супермаркета и убрать продукты в холодильник/шкаф, не протирая упаковки.",
            "target_suds": 35,
            "current_suds": 35,
            "completions": 0,
            "status": "Ожидает",
        },
        {
            "step_order": 3,
            "title": "Сесть на домашний стул или диван в одежде с улицы",
            "description": "Посидеть 10 минут в уличных джинсах/брюках дома, не переодеваясь мгновенно и не стирая после этого покрывало.",
            "target_suds": 45,
            "current_suds": 45,
            "completions": 0,
            "status": "Ожидает",
        },
        {
            "step_order": 4,
            "title": "Открыть входную дверь и нажать кнопку лифта всей ладонью",
            "description": "Коснуться ручки двери подъезда и кнопки лифта открытой рукой (не локтем и не через салфетку) и не использовать антисептик.",
            "target_suds": 55,
            "current_suds": 55,
            "completions": 0,
            "status": "Ожидает",
        },
        {
            "step_order": 5,
            "title": "Сократить мытье рук до 15–20 секунд и 1 намыливания",
            "description": "При плановом мытье рук намылить их только один раз, смыть водой и сразу выйти из ванной, даже если осталось чувство «недостаточной чистоты».",
            "target_suds": 65,
            "current_suds": 65,
            "completions": 0,
            "status": "Ожидает",
        },
        {
            "step_order": 6,
            "title": "Коснуться дверной ручки/предмета, а затем своего лица или одежды",
            "description": "Дотронуться до «нестерильного» предмета и после этого намеренно коснуться щеки, волос или домашней футболки без последующего умывания.",
            "target_suds": 75,
            "current_suds": 75,
            "completions": 0,
            "status": "Ожидает",
        },
        {
            "step_order": 7,
            "title": "Съесть печенье или фрукт в кафе/на прогулке без идеальной стерилизации рук",
            "description": "Ограничиться обычной гигиеной или взять еду руками после касания меню/стола, проживая неопределенность без проверок.",
            "target_suds": 85,
            "current_suds": 85,
            "completions": 0,
            "status": "Ожидает",
        },
    ],
    "en": [
        {
            "step_order": 1,
            "title": "Do not wipe smartphone and keys after coming home",
            "description": "Come home from outside, wash hands once normally (up to 20 seconds), and use your phone without alcohol or sanitizing wipes.",
            "target_suds": 25,
            "current_suds": 25,
            "completions": 0,
            "status": "In Progress",
        },
        {
            "step_order": 2,
            "title": "Put groceries on the table without washing packages",
            "description": "Unpack grocery bags and put items into the fridge or pantry without wiping down the packaging.",
            "target_suds": 35,
            "current_suds": 35,
            "completions": 0,
            "status": "Pending",
        },
        {
            "step_order": 3,
            "title": "Sit on a home chair or couch in outdoor clothes",
            "description": "Sit for 10 minutes at home in your outdoor jeans/pants without changing immediately or washing the throw blanket.",
            "target_suds": 45,
            "current_suds": 45,
            "completions": 0,
            "status": "Pending",
        },
        {
            "step_order": 4,
            "title": "Open the entrance door and press the elevator button with your bare hand",
            "description": "Touch the building door handle and elevator button with your open palm (no elbow or tissue) without using hand sanitizer.",
            "target_suds": 55,
            "current_suds": 55,
            "completions": 0,
            "status": "Pending",
        },
        {
            "step_order": 5,
            "title": "Limit handwashing to 15–20 seconds and 1 lather",
            "description": "During normal handwashing, soap your hands only once, rinse, and leave the bathroom immediately even if they feel 'not clean enough'.",
            "target_suds": 65,
            "current_suds": 65,
            "completions": 0,
            "status": "Pending",
        },
        {
            "step_order": 6,
            "title": "Touch a doorknob/object and then touch your face or clothes",
            "description": "Touch a 'non-sterile' object and then intentionally touch your cheek, hair, or home shirt without washing afterwards.",
            "target_suds": 75,
            "current_suds": 75,
            "completions": 0,
            "status": "Pending",
        },
        {
            "step_order": 7,
            "title": "Eat a snack or fruit at a cafe/outdoors without perfect hand sterilization",
            "description": "Use only basic normal hygiene or hold food after touching a menu/table, embracing uncertainty without checking.",
            "target_suds": 85,
            "current_suds": 85,
            "completions": 0,
            "status": "Pending",
        },
    ],
}

HEALTHY_HYGIENE_GUIDELINES_I18N = {
    "ru": (
        "Памятка здоровой нормы (чтобы отличать гигиену от ритуала ОКР):\n"
        "• Обычное мытье рук длится 15–20 секунд (одно намыливание теплой водой) — этого достаточно.\n"
        "• Нормальные поводы помыть руки: после прихода с улицы, после туалета, перед едой/готовкой, при видимой грязи.\n"
        "• Если руки уже вымыты, но возникла мысль «а вдруг я коснулся крана / полотенца / дверной ручки в квартире» — повторное мытье является ритуалом ОКР, от него важно воздержаться."
    ),
    "en": (
        "Healthy Hygiene Reference (distinguishing normal hygiene from OCD rituals):\n"
        "• Normal handwashing takes 15–20 seconds (one lather with soap and warm water) — that is plenty.\n"
        "• Normal times to wash hands: after coming home from outside, after the restroom, before eating/cooking, or when visibly dirty.\n"
        "• If your hands are already washed, but the thought pops up “what if I touched the faucet / towel / indoor doorknob” — re-washing is an OCD compulsion and should be resisted."
    ),
}

UI_TEXTS = {
    "ru": {
        "window_title": "Спокойный шаг — КПТ и ERP дневник при ОКР",
        "app_name": "🌿 Спокойный шаг",
        "app_subtitle": "КПТ и ERP терапия при ОКР\n(работа со страхом заражения)",
        "sos_hero_btn": "⏱ SOS: Хочу выполнить ритуал",
        "nav_dashboard": "📊  Обзор и прогресс",
        "nav_diary": "📓  Дневник КПТ / ERP",
        "nav_sos": "🌊  Серфинг тревоги (Таймер)",
        "nav_erp": "🪜  Лестница экспозиции",
        "nav_distortions": "🧠  Ловушки ОКР и ответы",
        "erp_rule_title": "💡 Правило ERP терапии:",
        "erp_rule_quote": "«Чувство грязи и тревога — это просто ложный сигнал мозга, а не инфекция. Мне не нужно смывать тревогу водой».",
        "theme_label": "Тема:",
        "theme_dark": "Тёмная",
        "theme_light": "Светлая",
        "lang_label": "Язык / Lang:",
        "donate_btn": "☕ Поддержать автора",
        # Dashboard
        "dash_welcome_title": "Добро пожаловать в твое безопасное пространство КПТ-терапии",
        "dash_welcome_sub": (
            "Каждый раз, когда ты выбираешь не перемывать руки, не протирать предметы и выдерживаешь неопределенность, "
            "твой мозг строит новые нейронные связи и ослабляет ОКР."
        ),
        "btn_new_entry": "+ Новая запись в дневник",
        "btn_export": "📄 Экспорт отчета",
        "card_entries_title": "Записей в дневнике",
        "card_entries_sub": "Разобранных эпизодов ОКР",
        "card_entries_detail": "Удержался: {full} | Отсрочил: {part}",
        "card_erp_title": "Индекс ERP-свободы",
        "card_erp_sub": "Доля эпизодов без немедленной компульсии",
        "card_drop_title": "Снижение тревоги",
        "card_drop_sub": "В среднем тревога падает на {drop} пунктов",
        "card_steps_title": "Тренировки и выдержка",
        "card_steps_sub": "Освоено ERP: {m}/{t} | Выдержка SOS: {mins} мин",
        "chart_title": "📈 Динамика уровня тревоги (последние 15 эпизодов)",
        "chart_legend": "● Оранжевая линия — пик тревоги при триггере   ● Зеленая линия — тревога после КПТ/ERP",
        "chart_empty": "Здесь появится график твоей тревоги ДО и ПОСЛЕ, когда ты добавишь первые записи в Дневник КПТ",
        "hygiene_title": "🧼 Обычная гигиена vs Ритуал ОКР",
        "wins_title": "🏆 Как работать с этим дневником при страхе заражения",
        "wins_guide": (
            "1. Когда коснулся «опасного» предмета и захотелось помыть/протереть — нажми кнопку «SOS: Хочу выполнить ритуал».\n"
            "2. Поставь таймер хотя бы на 10–15 минут. Наблюдай, как волна тревоги проходит пик и начинает стихать сама.\n"
            "3. Запиши эпизод в «Дневник КПТ / ERP»: назови ловушку мышления (например, непереносимость неопределенности или заражение по цепочке).\n"
            "4. Выбирай по 1 шагу из «Лестницы экспозиции» и тренируй контакт с триггерами специально — так ты забираешь власть у ОКР."
        ),
        "export_dialog_title": "Сохранить отчет КПТ-дневника",
        "export_default_name": "Отчет_КПТ_Дневник_ОКР.txt",
        "export_ok_title": "Отчет сохранен",
        "export_ok_msg": "Отчет успешно сохранен в файл:\n{path}\n\nТы можешь использовать его для отслеживания прогресса или показать своему КПТ-терапевту.",
        # Diary
        "diary_form_title": "📝 Новая запись эпизода ОКР (СМЭР + ERP)",
        "diary_form_sub": "Фиксируй момент, когда возник страх заражения, чтобы отделить реальность от голоса ОКР.",
        "diary_f1": "1. Ситуация / Триггер (выбери типичный или опиши свой):",
        "diary_trigger_preset": "— Выбрать быстрый шаблон триггера —",
        "diary_trigger_ph": "Например: Коснулся ручки двери в подъезде, а потом телефона...",
        "diary_f2": "2. Навязчивая мысль / Страх ОКР (чем именно пугает мозг?):",
        "diary_f3": "3. Уровень тревоги / дискомфорта на пике: {val}%",
        "diary_f4": "4. Какие ловушки ОКР здесь сработали?",
        "diary_f5": "5. Какой ритуал (компульсию) требовало сделать ОКР?",
        "diary_comp_preset": "— Выбрать типичный ритуал —",
        "diary_comp_ph": "Например: Вымыть руки 3 раза с мылом и протереть телефон спиртом",
        "diary_f6": "6. Твой выбор (ERP — предотвращение ритуала):",
        "outcome_resisted": "Удержался от ритуала",
        "outcome_delayed": "Отсрочил / Сократил ритуал",
        "outcome_performed": "Выполнил ритуал",
        "diary_delay_lbl": "Время отсрочки / выдержки без ритуала (минут):",
        "diary_f7": "7. Рациональный КПТ-ответ (принятие неопределенности):",
        "btn_ai_helper": "✨ Помочь составить ответ",
        "diary_f8": "8. Уровень тревоги ПОСЛЕ разбора / выдержки: {val}%",
        "btn_save_diary": "💾 Сохранить запись в дневник КПТ",
        "diary_list_title": "📚 История твоих записей и побед",
        "diary_search_ph": "🔍 Поиск по триггерам, мыслям или искажениям...",
        "btn_search": "Найти",
        "diary_empty": "Записей пока нет.\nДобавь свой первый разбор триггера слева — это уже шаг к снижению тревоги!",
        "lbl_anxiety_short": "Тревога: {b}% → {a}%",
        "lbl_trigger_item": "Триггер: {t}",
        "lbl_thought_item": "Мысль ОКР: «{t}»",
        "lbl_meta_item": "Ловушки: {d} | Желаемый ритуал: {c}",
        "lbl_cbt_item": "🌱 КПТ-ответ:\n{r}",
        "btn_delete_entry": "Удалить запись",
        "warn_fill_title": "Заполни поля",
        "warn_fill_msg": "Пожалуйста, укажи хотя бы ситуацию-триггер или навязчивую мысль.",
        "confirm_del_title": "Удаление записи",
        "confirm_del_msg": "Удалить эту запись из дневника?",
        # SOS
        "sos_title": "🌊 Серфинг тревоги: Таймер отсрочки ритуала",
        "sos_sub": (
            "Когда очень хочется помыть руки, воспользоваться антисептиком или проверить «чистоту» — "
            "не говори себе «никогда», просто отложи ритуал на время таймера."
        ),
        "sos_urge_ph": "Что сейчас хочется сделать? (напр.: Повторно помыть руки / протереть стол)",
        "sos_dur_lbl": "Длительность отсрочки:",
        "sos_min_unit": "{m} мин",
        "btn_sos_start": "▶ Начать выдержку",
        "btn_sos_resume": "▶ Продолжить выдержку",
        "btn_sos_pause": "⏸ Пауза",
        "btn_sos_reset": "🔄 Сброс",
        "btn_sos_done": "✅ Я удержался! (Сохранить)",
        "sos_measure_lbl": "Отметь уровень тревоги сейчас: {val}%",
        "btn_sos_mark": "📍 Отметить точку на кривой",
        "sos_chart_empty": "Нажимай «Отметить точку на кривой» каждые 2–3 минуты,\nчтобы увидеть, как тревога идет на спад без ритуала",
        "sos_right_title": "🛡 Терапевтическая опора в момент тревоги",
        "btn_prev_card": "← Предыдущая карточка",
        "btn_next_card": "Следующая карточка →",
        "breath_title": "🌬 Успокаивающее дыхание (чтобы снять спазм в теле)",
        "breath_idle": "Нажми «Запустить ритм дыхания», чтобы дышать по схеме 4-4-6",
        "btn_breath_start": "Запустить ритм дыхания",
        "btn_breath_stop": "Остановить дыхание",
        "breath_in": "🌿 Медленный вдох через нос... (4 сек)",
        "breath_hold": "⏸ Спокойная пауза... (4 сек)",
        "breath_out": "🍃 Плавный длинный выдох... (6 сек)",
        "sos_hist_title": "📋 Последние сессии выдержки (SOS):",
        "sos_hist_empty": "Пока нет сохраненных сессий таймера.",
        "sos_hist_item": "🗓 {dt} | ⏱ {m} мин | Тревога: {s}% → {e}%",
        "sos_hist_urge": "Импульс: {u}",
        "sos_done_popup_title": "Отличная выдержка!",
        "sos_done_popup_msg": "Время таймера вышло! Ты выдержал паузу без ритуала.\nОбрати внимание, насколько изменилась твоя тревога, и нажми «Я удержался! (Сохранить)».",
        "sos_saved_title": "Победа сохранена!",
        "sos_saved_msg": "Сессия выдержки записана!\nТревога изменилась с {s}% до {e}%.",
        # ERP
        "erp_header_title": "🪜 Лестница экспозиции и предотвращения реакций (ERP)",
        "erp_header_sub": (
            "Экспозиция (ERP) — это постепенная тренировка контакта с пугающими ситуациями без выполнения ритуалов. "
            "Начни с шагов, которые вызывают умеренную тревогу (25–45%), и повторяй их, пока мозг не привыкнет (тревога упадет ниже 25%)."
        ),
        "erp_step_hdr": "Ступень #{idx}  •  Начальный страх: {t}%  →  Текущий: {c}%",
        "erp_status_badge": "  {st} (Практик: {cnt})  ",
        "btn_erp_log": "🎯 Записать тренировку этого шага",
        "btn_erp_toggle_st": "Отметить как «{st}»",
        "btn_delete_short": "Удалить",
        "erp_add_title": "➕ Добавить свой шаг в лестницу ERP",
        "erp_add_f1": "Название шага (какое действие тренируем?):",
        "erp_add_f1_ph": "Напр.: Дотронуться до ручки в подъезде и не мыть руки",
        "erp_add_f2": "Условие предотвращения ритуала (как именно делаем?):",
        "erp_add_suds": "Ожидаемый уровень тревоги (SUDS): {val}%",
        "btn_erp_add": "Добавить шаг в лестницу",
        "erp_rules_title": "📌 3 золотых правила успешной экспозиции:",
        "erp_rules_body": (
            "1. Никаких скрытых ритуалов (не успокаивай себя мысленно «там точно не было микробов» — наоборот, допускай неопределенность).\n\n"
            "2. Оставайся в ситуации, пока тревога не снизится хотя бы на треть или вдвое.\n\n"
            "3. Хвали себя за сам факт смелости пойти навстречу страху!"
        ),
        "status_mastered": "Освоено",
        "status_in_progress": "В работе",
        "status_pending": "Ожидает",
        "modal_erp_title": "Запись тренировки экспозиции (ERP)",
        "modal_erp_hdr": "Тренировка шага:\n{title}",
        "modal_erp_peak": "Пиковая тревога во время контакта: {val}%",
        "modal_erp_end": "Тревога в конце практики (без ритуала): {val}%",
        "modal_erp_dur": "Длительность экспозиции (минут):",
        "modal_erp_notes": "Заметка / вывод для себя:",
        "modal_erp_notes_ph": "Например: Сначала было страшно, но через 10 минут тревога спала сама!",
        "btn_modal_save": "✅ Сохранить тренировку",
        # Distortions
        "dist_header_title": "🧠 Главные когнитивные искажения при ОКР (страх заражения)",
        "dist_header_sub": (
            "ОКР — очень хитрый рассказчик. Оно использует специальные «ловушки мышления», чтобы заставить тебя "
            "поверить в угрозу и выполнить ритуал. Когда ты узнаёшь ловушку по имени, она теряет над тобой власть."
        ),
        "dist_ocd_says": "🗣 Как говорит ОКР:\n{ex}",
        "dist_cbt_says": "🌱 Здоровый КПТ-ответ:\n{resp}",
    },
    "en": {
        "window_title": "Calm Step — CBT & ERP Journal for OCD",
        "app_name": "🌿 Calm Step",
        "app_subtitle": "CBT & ERP Therapy for OCD\n(Contamination & Germ Fear)",
        "sos_hero_btn": "⏱ SOS: Urge to Do a Ritual",
        "nav_dashboard": "📊  Overview & Progress",
        "nav_diary": "📓  CBT / ERP Thought Journal",
        "nav_sos": "🌊  Anxiety Surfing (Timer)",
        "nav_erp": "🪜  ERP Exposure Ladder",
        "nav_distortions": "🧠  OCD Traps & Responses",
        "erp_rule_title": "💡 Golden Rule of ERP:",
        "erp_rule_quote": "“The feeling of dirtiness and anxiety is just a false brain alarm, not an infection. I don't need to wash anxiety away with water.”",
        "theme_label": "Theme:",
        "theme_dark": "Dark",
        "theme_light": "Light",
        "lang_label": "Language:",
        "donate_btn": "☕ Support the Author",
        # Dashboard
        "dash_welcome_title": "Welcome to your safe space for CBT & ERP therapy",
        "dash_welcome_sub": (
            "Every time you choose not to re-wash your hands, not to wipe down objects, and tolerate uncertainty, "
            "your brain builds new neural pathways and weakens OCD."
        ),
        "btn_new_entry": "+ New Journal Entry",
        "btn_export": "📄 Export Report",
        "card_entries_title": "Journal Entries",
        "card_entries_sub": "Analyzed OCD episodes",
        "card_entries_detail": "Resisted: {full} | Delayed: {part}",
        "card_erp_title": "ERP Freedom Index",
        "card_erp_sub": "Episodes without immediate compulsion",
        "card_drop_title": "Anxiety Reduction",
        "card_drop_sub": "On average anxiety drops by {drop} pts",
        "card_steps_title": "Practices & Surfing",
        "card_steps_sub": "Mastered ERP: {m}/{t} | SOS Surfing: {mins} min",
        "chart_title": "📈 Anxiety Level Dynamics (last 15 episodes)",
        "chart_legend": "● Orange line — peak anxiety at trigger   ● Green line — anxiety after CBT/ERP",
        "chart_empty": "Your BEFORE and AFTER anxiety chart will appear here once you add your first CBT Journal entries",
        "hygiene_title": "🧼 Normal Hygiene vs OCD Ritual",
        "wins_title": "🏆 How to use this journal for contamination OCD",
        "wins_guide": (
            "1. When you touch a 'contaminated' object and feel the urge to wash/wipe — click “SOS: Urge to Do a Ritual”.\n"
            "2. Set the timer for at least 10–15 minutes. Watch how the anxiety wave passes its peak and starts subsiding on its own.\n"
            "3. Log the episode in the “CBT / ERP Thought Journal”: name the cognitive trap (e.g., intolerance of uncertainty or chain contamination).\n"
            "4. Pick 1 step from the “ERP Exposure Ladder” and practice facing triggers intentionally — that is how you take power back from OCD."
        ),
        "export_dialog_title": "Save CBT Journal Report",
        "export_default_name": "CBT_OCD_Journal_Report.txt",
        "export_ok_title": "Report Saved",
        "export_ok_msg": "Your report was successfully saved to:\n{path}\n\nYou can use it to track your progress or share it with your CBT therapist.",
        # Diary
        "diary_form_title": "📝 New OCD Episode Entry (CBT + ERP)",
        "diary_form_sub": "Capture the moment contamination fear appears so you can separate reality from the voice of OCD.",
        "diary_f1": "1. Situation / Trigger (pick a common one or describe yours):",
        "diary_trigger_preset": "— Select a quick trigger template —",
        "diary_trigger_ph": "E.g.: Touched the building doorknob and then my smartphone...",
        "diary_f2": "2. Intrusive Thought / OCD Fear (what is your brain warning you about?):",
        "diary_f3": "3. Peak Anxiety / Discomfort Level: {val}%",
        "diary_f4": "4. Which OCD cognitive traps are active here?",
        "diary_f5": "5. What ritual (compulsion) was OCD demanding?",
        "diary_comp_preset": "— Select a common ritual —",
        "diary_comp_ph": "E.g.: Wash hands 3 times with soap and wipe phone with alcohol",
        "diary_f6": "6. Your ERP Choice (Response Prevention):",
        "outcome_resisted": "Resisted ritual",
        "outcome_delayed": "Delayed / Reduced ritual",
        "outcome_performed": "Performed ritual",
        "diary_delay_lbl": "Delay / endurance time without ritual (minutes):",
        "diary_f7": "7. Rational CBT Response (embracing uncertainty):",
        "btn_ai_helper": "✨ Help build response",
        "diary_f8": "8. Anxiety Level AFTER reflection / waiting: {val}%",
        "btn_save_diary": "💾 Save Entry to CBT Journal",
        "diary_list_title": "📚 History of Your Entries & Wins",
        "diary_search_ph": "🔍 Search triggers, thoughts, or distortions...",
        "btn_search": "Search",
        "diary_empty": "No entries yet.\nAdd your first trigger breakdown on the left — that's already a step toward lowering anxiety!",
        "lbl_anxiety_short": "Anxiety: {b}% → {a}%",
        "lbl_trigger_item": "Trigger: {t}",
        "lbl_thought_item": "OCD Thought: “{t}”",
        "lbl_meta_item": "Traps: {d} | Urged ritual: {c}",
        "lbl_cbt_item": "🌱 CBT Response:\n{r}",
        "btn_delete_entry": "Delete entry",
        "warn_fill_title": "Fill in fields",
        "warn_fill_msg": "Please enter at least the trigger situation or the intrusive thought.",
        "confirm_del_title": "Delete Entry",
        "confirm_del_msg": "Delete this entry from the journal?",
        # SOS
        "sos_title": "🌊 Anxiety Surfing: Ritual Delay Timer",
        "sos_sub": (
            "When you feel a strong urge to wash your hands, use sanitizer, or check for 'cleanliness' — "
            "don't tell yourself 'never', just postpone the ritual while the timer runs."
        ),
        "sos_urge_ph": "What do you feel urged to do right now? (e.g., Re-wash hands / wipe desk)",
        "sos_dur_lbl": "Delay duration:",
        "sos_min_unit": "{m} min",
        "btn_sos_start": "▶ Start Surfing",
        "btn_sos_resume": "▶ Resume Surfing",
        "btn_sos_pause": "⏸ Pause",
        "btn_sos_reset": "🔄 Reset",
        "btn_sos_done": "✅ I Resisted! (Save Win)",
        "sos_measure_lbl": "Rate your anxiety right now: {val}%",
        "btn_sos_mark": "📍 Plot point on curve",
        "sos_chart_empty": "Click “Plot point on curve” every 2–3 minutes\nto watch your anxiety naturally subside without a ritual",
        "sos_right_title": "🛡 Therapeutic Anchor During Anxiety",
        "btn_prev_card": "← Previous Card",
        "btn_next_card": "Next Card →",
        "breath_title": "🌬 Grounding Breath (to release physical tension)",
        "breath_idle": "Click “Start Breathing Rhythm” to breathe in a 4-4-6 pattern",
        "btn_breath_start": "Start Breathing Rhythm",
        "btn_breath_stop": "Stop Breathing",
        "breath_in": "🌿 Slow inhale through your nose... (4 sec)",
        "breath_hold": "⏸ Calm pause... (4 sec)",
        "breath_out": "🍃 Smooth long exhale... (6 sec)",
        "sos_hist_title": "📋 Recent SOS Surfing Sessions:",
        "sos_hist_empty": "No saved timer sessions yet.",
        "sos_hist_item": "🗓 {dt} | ⏱ {m} min | Anxiety: {s}% → {e}%",
        "sos_hist_urge": "Urge: {u}",
        "sos_done_popup_title": "Great Endurance!",
        "sos_done_popup_msg": "Timer finished! You paused without performing the ritual.\nNotice how your anxiety changed, and click “I Resisted! (Save Win)”.",
        "sos_saved_title": "Win Saved!",
        "sos_saved_msg": "Surfing session recorded!\nAnxiety changed from {s}% to {e}%.",
        # ERP
        "erp_header_title": "🪜 Exposure and Response Prevention (ERP) Ladder",
        "erp_header_sub": (
            "Exposure (ERP) is gradual practice of facing feared situations without performing compulsions. "
            "Start with steps that cause moderate anxiety (25–45%) and repeat them until your brain habituates (anxiety drops below 25%)."
        ),
        "erp_step_hdr": "Step #{idx}  •  Initial fear: {t}%  →  Current: {c}%",
        "erp_status_badge": "  {st} (Practices: {cnt})  ",
        "btn_erp_log": "🎯 Log Practice for This Step",
        "btn_erp_toggle_st": "Mark as “{st}”",
        "btn_delete_short": "Delete",
        "erp_add_title": "➕ Add Custom Step to ERP Ladder",
        "erp_add_f1": "Step title (what action are we practicing?):",
        "erp_add_f1_ph": "E.g.: Touch the building doorknob and don't wash hands",
        "erp_add_f2": "Response prevention rule (how exactly do we do it?):",
        "erp_add_suds": "Expected anxiety level (SUDS): {val}%",
        "btn_erp_add": "Add Step to Ladder",
        "erp_rules_title": "📌 3 Golden Rules of Successful Exposure:",
        "erp_rules_body": (
            "1. No mental rituals (don't reassure yourself 'there were definitely no germs there' — instead, allow uncertainty).\n\n"
            "2. Stay with the feeling until anxiety drops by at least one-third or half.\n\n"
            "3. Praise yourself for the courage to step toward your fear!"
        ),
        "status_mastered": "Mastered",
        "status_in_progress": "In Progress",
        "status_pending": "Pending",
        "modal_erp_title": "Log ERP Exposure Practice",
        "modal_erp_hdr": "Practicing step:\n{title}",
        "modal_erp_peak": "Peak anxiety during exposure: {val}%",
        "modal_erp_end": "Anxiety at end of practice (no ritual): {val}%",
        "modal_erp_dur": "Exposure duration (minutes):",
        "modal_erp_notes": "Personal note / takeaway:",
        "modal_erp_notes_ph": "E.g.: Scary at first, but after 10 minutes the anxiety dropped on its own!",
        "btn_modal_save": "✅ Save Practice",
        # Distortions
        "dist_header_title": "🧠 Core OCD Cognitive Distortions (Contamination Fear)",
        "dist_header_sub": (
            "OCD is a very clever storyteller. It uses specific 'thinking traps' to convince you "
            "that danger is imminent and force a ritual. When you name the trap, it loses its power over you."
        ),
        "dist_ocd_says": "🗣 What OCD says:\n{ex}",
        "dist_cbt_says": "🌱 Healthy CBT response:\n{resp}",
    },
}

# Обратная совместимость для импортов по умолчанию
COGNITIVE_DISTORTIONS = COGNITIVE_DISTORTIONS_I18N["ru"]
COMMON_TRIGGERS = COMMON_TRIGGERS_I18N["ru"]
COMMON_COMPULSIONS = COMMON_COMPULSIONS_I18N["ru"]
SOS_CARDS = SOS_CARDS_I18N["ru"]
DEFAULT_ERP_LADDER = DEFAULT_ERP_LADDER_I18N["ru"]
HEALTHY_HYGIENE_GUIDELINES = HEALTHY_HYGIENE_GUIDELINES_I18N["ru"]


def build_cbt_helper_suggestion(
    trigger: str,
    thought: str,
    distortions: list[str],
    outcome: str,
    lang: str = "ru",
) -> str:
    """
    Генерирует поддерживающий КПТ/ERP-ответ на выбранном языке (ru / en).
    """
    if lang == "en":
        lines = [
            "1. Observation: Right now my brain is reacting to a trigger with an intrusive contamination thought. "
            "High anxiety is just a false alarm from my amygdala, not proof of real danger."
        ]
        if "Overestimation of threat" in distortions or "Catastrophizing" in distortions:
            lines.append(
                "2. Fact-Checking: OCD is presenting a scary fantasy as an inevitable catastrophe. "
                "In reality, contact with the everyday environment is a normal part of life that my body is built to handle."
            )
        if "Intolerance of uncertainty" in distortions:
            lines.append(
                "2. Embracing Uncertainty: I don't need 100% certainty that everything is sterile. "
                "I allow myself to say: “Maybe there are germs, maybe not — I choose not to check.”"
            )
        if "Emotional reasoning" in distortions:
            lines.append(
                "2. Separating Feelings from Facts: The sensation of 'dirtiness' on my skin is caused by my focused attention and anxiety. "
                "Feeling dirty does not equal dangerous contamination."
            )
        if "Chain contamination" in distortions:
            lines.append(
                "2. Breaking the Chain: I refuse to track what touched what. "
                "Rules of 'chain contamination' are dictated by OCD, and I choose not to obey them."
            )

        if outcome in ("Resisted ritual", "Удержался от ритуала"):
            lines.append(
                "3. My ERP Choice: I resisted the compulsion! By allowing anxiety to exist and fade on its own, "
                "I am retraining my brain and reclaiming my freedom."
            )
        elif outcome in ("Delayed / Reduced ritual", "Отсрочил / Сократил ритуал"):
            lines.append(
                "3. My ERP Choice: I delayed or reduced the ritual — that is an important step forward! "
                "Next time I will give anxiety a few more minutes to drop on its own."
            )
        else:
            lines.append(
                "3. Self-Compassion: This time the anxiety felt overwhelming and I performed the ritual. "
                "I don't judge myself — I notice this trigger, and next time I'll try delaying the action by 5–10 minutes."
            )
        return "\n\n".join(lines)

    # Русская версия
    lines = [
        "1. Наблюдение: Сейчас мой мозг реагирует на триггер навязчивой мыслью о заражении. "
        "Высокая тревога — это просто ложная тревога миндалевидного тела, а не доказательство реальной угрозы."
    ]

    if "Переоценка угрозы" in distortions or "Катастрофизация" in distortions:
        lines.append(
            "2. Проверка фактов: ОКР выдает пугающую фантазию за неизбежность. "
            "На самом деле контакт с обычной средой — часть нормальной жизни, с которой мой организм умеет справляться."
        )
    if "Непереносимость неопределенности" in distortions:
        lines.append(
            "2. Принятие неопределенности: Я не обязан знать на 100%, стерильно ли всё вокруг. "
            "Я разрешаю себе сказать: «Возможно да, возможно нет — я выбираю не проверять»."
        )
    if "Эмоциональное обоснование" in distortions:
        lines.append(
            "2. Разделение чувств и фактов: Ощущение «грязи» на коже вызвано фокусом моего внимания и тревогой. "
            "Чувство нечистоты не равно реальному опасному заражению."
        )
    if "Заражение по цепочке" in distortions:
        lines.append(
            "2. Стоп-цепочка: Я отказываюсь отслеживать, чего касался предмет. "
            "Правила «заражения по цепочке» продиктованы ОКР, я выбираю им не подчиняться."
        )

    if outcome in ("Удержался от ритуала", "Resisted ritual"):
        lines.append(
            "3. Мой выбор (ERP): Я удержался от компульсии! Позволяя тревоге побыть и уйти самостоятельно, "
            "я переобучаю свой мозг и возвращаю себе свободу."
        )
    elif outcome in ("Отсрочил / Сократил ритуал", "Delayed / Reduced ritual"):
        lines.append(
            "3. Мой выбор (ERP): Я смог отсрочить или сократить ритуал — это важный шаг! "
            "В следующий раз я попробую дать тревоге ещё немного времени снизиться самой."
        )
    else:
        lines.append(
            "3. Без самокритики: В этот раз тревога оказалась сильной, и я выполнил ритуал. "
            "Я не ругаю себя — я замечаю этот триггер и в следующий раз попробую отсрочить действие хотя бы на 5–10 минут."
        )

    return "\n\n".join(lines)
