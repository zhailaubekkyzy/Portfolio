"""Texts and generated blocks for the "ChatGPT for kids" case (training case). Every text is (Russian, English)."""

T = {
 "title": ("ChatGPT для детей: от идеи до пилота за 12 недель", "ChatGPT for Kids: from Idea to Pilot in 12 Weeks"),
 "desc": ("Учебный кейс: план запуска детского ИИ-приложения, роли, безопасность и работа с данными.", "Training case: launch plan for a kids' AI app — roles, safety and data."),
 "search": ("Кейс продакт-менеджера: план запуска детского ИИ-приложения на 12 недель. Интерактивная шкала фаз, матрица ролей, границы scope, правила остановки пилота, чувствительные данные и путь от данных к решению.",
            "A product manager case study: a 12-week launch plan for a kids' AI chat app. Interactive phase timeline, role matrix, scope limits, pilot stop rules, sensitive data and the path from data to a decision."),
 "home": ("← Портфолио", "← Portfolio"),
 "n_plan": ("План", "Plan"), "n_roles": ("Роли", "Roles"), "n_scope": ("Scope", "Scope"), "n_safety": ("Безопасность", "Safety"),
 "n_feedback": ("Обратная связь", "Feedback"), "n_data": ("Данные", "Data"), "n_insight": ("Решения", "Decisions"),
 "eyebrow": ("Project management · AI · Series A стартап", "Project management · AI · Series A startup"),
 "h1": ("ChatGPT для детей: от идеи до пилота за 12 недель", "ChatGPT for Kids: from idea to pilot in 12 weeks"),
 "lead": ("Команда из четырёх инженеров и дизайнера должна за квартал выпустить draft-версию и проверить её с детьми сотрудников. Я спланировала запуск как PM и TPM: кто что делает, что режем первым, когда останавливаемся и как превращаем данные в решения.",
          "Four engineers and a designer have one quarter to ship a draft version and test it with employees' children. I planned the launch as PM and TPM: who does what, what we cut first, when we stop, and how data turns into decisions."),
 "note": ("Учебный кейс: пилот не проводился, цифры — допущения", "Training case: no pilot was run, figures are assumptions"),
 "h_plan": ("План: пять фаз, пять решений", "Plan: five phases, five decisions"),
 "s_plan": ("Каждая фаза заканчивается решением. Нажмите на фазу, чтобы увидеть действия и ответственных.", "Every phase ends with a decision. Tap a phase to see the actions and owners."),
 "h_roles": ("Роли: в каждой фазе отвечает один человек", "Roles: one accountable person per phase"),
 "s_roles": ("Отдельного QA в команде нет, поэтому в фазе Testing участвуют все.", "The team has no dedicated QA, so everyone takes part in Testing."),
 "h_scope": ("Scope: 5–8 лет вместо 2–12", "Scope: ages 5–8 instead of 2–12"),
 "s_scope": ("Двухлетний не читает, двенадцатилетний пишет сам. По сути это разные продукты, поэтому начинаем с одной группы, если опрос сотрудников подтвердит, что таких детей достаточно.",
             "A two-year-old cannot read and a twelve-year-old types freely. These are different products, so we start with one group, provided the employee survey confirms there are enough children of that age."),
 "h_cut": ("Что режем, если отстаём", "What we cut if we fall behind"),
 "s_cut": ("Проверка в конце недели 6: работает ли путь «вопрос → фильтр → ответ». Если нет, режем в этом порядке.", "Checkpoint at the end of week 6: does “question → filter → answer” work? If not, we cut in this order."),
 "h_safety": ("Безопасность: когда можно к детям и когда стоп", "Safety: when children can start and when we stop"),
 "s_safety": ("Ноль ошибок на 200 запросах ещё не доказывает безопасность: реальная доля провалов может достигать 1,5%. Поэтому тестируем 300 запросов на каждую критичную категорию, тогда предел около 1%.",
              "Zero failures in 200 prompts does not prove safety: the true failure rate could still be up to 1.5%. So we test 300 prompts per critical category, which lowers that limit to about 1%."),
 "rule3": ("Правило трёх: при нуле ошибок верхняя граница 95% ≈ 3 / n. Тесты повторяем после каждой смены промпта или модели.", "Rule of three: with zero failures, the 95% upper bound is about 3 / n. Tests are rerun after every prompt or model change."),
 "h_gate": ("Пускаем детей, если", "Children can start if"),
 "h_stop": ("Правила остановки", "Stop rules"),
 "h_distress": ("Если ребёнок пишет о насилии или самоповреждении", "If a child writes about abuse or self-harm"),
 "h_eth": ("Этика пилота с коллегами", "Ethics of a pilot with colleagues"),
 "h_feedback": ("Обратная связь: ребёнок пользуется, родитель решает", "Feedback: the child uses it, the parent decides"),
 "s_feedback": ("Дети часто говорят «нравится» из вежливости, поэтому поведению верю больше, чем словам.", "Children often say “I like it” to be polite, so I trust behaviour more than words."),
 "ns_l": ("Главная метрика", "North Star"),
 "ns": ("Полезные и безопасные диалоги на ребёнка в неделю", "Useful and safe conversations per child per week"),
 "ns_d": ("Время в приложении сюда не входит: для детского продукта «дольше» не значит «лучше». Если растут жалобы или ночное использование, функцию не выпускаем даже при лучшем retention.",
          "Time in the app is left out on purpose: for a kids' product, longer is not better. If complaints or night-time use grow, the feature does not ship, even with better retention."),
 "h_pilot": ("Цели пилота, если участвуют 10 детей", "Pilot targets if 10 children take part"),
 "s_pilot": ("Это ориентиры, а не результаты. Проценты на такой выборке обманывают, поэтому считаем детей. Пилот покажет проблемы UX и безопасности, но не докажет спрос: родители лояльны к компании.",
             "These are targets, not results. Percentages mislead at this size, so we count children. The pilot reveals UX and safety problems but does not prove demand: these parents are loyal to the company."),
 "h_data": ("Чувствительные данные: четыре вопроса к каждому полю", "Sensitive data: four questions for every field"),
 "s_data": ("Хотя бы одно «да» на первые три вопроса — поле чувствительное.", "One “yes” to any of the first three questions makes the field sensitive."),
 "h_msg": ("Почему весь свободный текст считаю чувствительным", "Why I treat all free text as sensitive"),
 "before": ("Ребёнок написал", "The child wrote"), "after": ("Уходит в LLM", "Sent to the LLM"),
 "msg_note": ("Маскирование скрывает личность, а сигнал тревоги остаётся и запускает протокол безопасности.", "Masking hides the identity, while the distress signal stays and triggers the safety protocol."),
 "h_pass": ("Паспорт данных", "Data passport"),
 "pass_note": ("Сроки предварительные, их утверждает юрист.", "Retention periods are provisional; a lawyer approves them."),
 "h_law": ("Какие правила меняют продукт", "Rules that change the product"),
 "h_insight": ("От данных к решению за шесть шагов", "From data to a decision in six steps"),
 "s_insight": ("Инструменты подобраны под маленькую команду: сначала простые, тяжёлые добавляем при росте.", "Tools are chosen for a small team: simple first, heavier ones as we grow."),
 "h_ex": ("Пример: почему уходят после первого ответа", "Example: why children leave after the first answer"),
 "ex_note": ("Условные цифры: 1 000 диалогов, по 500 в каждой группе. В 350 ребёнок ушёл после первого ответа.", "Illustrative figures: 1,000 conversations, 500 per group. In 350 the child left after the first answer."),
 "ex_axis": ("Доля ушедших после первого ответа", "Share who left after the first answer"),
 "h_learn": ("Ловушки, которые учтены в плане", "Traps this plan avoids"),
 "foot": ("Учебный кейс. Источники: FTC (COPPA Rule, поправки 2025 года), Apple App Review Guidelines 1.3, 5.1.2, 5.1.4. Не юридическая консультация.",
          "Training case. Sources: FTC (COPPA Rule, 2025 amendments), Apple App Review Guidelines 1.3, 5.1.2, 5.1.4. Not legal advice."),
}

KPIS = [
 (("12 недель", "12 weeks"), ("от kick-off до решения go / iterate / stop", "from kick-off to go / iterate / stop")),
 (("5 решений", "5 decisions"), ("без решения фаза не закрывается", "no phase closes without a decision")),
 (("300 тестов", "300 tests"), ("на каждую критичную категорию риска", "per critical risk category")),
 (("0 компромиссов", "0 trade-offs"), ("в фильтрах, согласии и удалении данных", "on filters, consent and data deletion")),
]

# name, first week, last week, gate, goal, actions[(who, text)], output
PHASES = [
 ("Initiation", 1, 1, ("Charter подписан", "Charter signed"),
  ("Договориться, зачем делаем и какое решение примем в конце", "Agree why we are building it and what we will decide at the end"),
  [("CEO", ("Утверждает цель, бюджет и дедлайн", "Approves the goal, budget and deadline")),
   ("PM", ("Опрашивает сотрудников-родителей: возраст детей, устройства, языки, страхи", "Surveys employee parents: children's ages, devices, languages, fears")),
   ("CTO", ("Оценивает реализуемость и главные техриски", "Assesses feasibility and the main technical risks")),
   ("Design", ("Участвует в беседах с семьями", "Joins the conversations with families")),
   ("Eng", ("Называют ограничения iOS, Android и LLM", "Flag iOS, Android and LLM constraints")),
   ("PM", ("Подключает юриста и детского психолога", "Brings in a lawyer and a child psychologist"))],
  ("Project Charter на одну страницу", "One-page project charter")),
 ("Planning", 2, 3, ("Scope заморожен", "Scope locked"),
  ("Проверить идею на прототипе и собрать реалистичный план", "Test the idea on a prototype and build a realistic plan"),
  [("Design", ("Делает прототип и проверяет его на 3–5 детях", "Builds a prototype and tests it with 3–5 children")),
   ("CTO", ("Проводит spike 2–3 дня: безопасность, скорость, цена LLM, детская речь", "Runs a 2–3 day spike: LLM safety, speed, cost, children's speech")),
   ("PM", ("Пишет PRD, критерии приёмки, карту зависимостей и рисков", "Writes the PRD, acceptance criteria, dependency and risk maps")),
   ("Eng", ("Согласуют API-контракт первым, чтобы работать параллельно на моках", "Agree the API contract first so they can work in parallel on mocks")),
   ("CEO", ("Утверждает scope и порядок сокращения", "Approves the scope and the cut order"))],
  ("PRD, backlog, реестр рисков, протокол безопасности", "PRD, backlog, risk register, safety protocol")),
 ("Development", 4, 8, ("Feature freeze", "Feature freeze"),
  ("Собрать полный путь ребёнка и родителя", "Build the full journey for child and parent"),
  [("Backend", ("Недели 4–5: backend, LLM и базовый чат", "Weeks 4–5: backend, LLM and basic chat")),
   ("iOS + Android", ("Недели 6–7: голос, чат, согласие родителя", "Weeks 6–7: voice, chat, parental consent")),
   ("Safety eng", ("Фильтры на входе и выходе, маскирование, kill switch", "Input and output filters, masking, kill switch")),
   ("Design", ("Проверяет каждую сборку на понятность для ребёнка", "Checks every build for child clarity")),
   ("PM", ("Снимает блокеры, ведёт демо и decision log, держит scope", "Clears blockers, runs demos and the decision log, holds the scope")),
   ("Team", ("Неделя 8 — буфер: интеграция и баги, новых функций нет", "Week 8 is a buffer: integration and bugs, no new features"))],
  ("Сборки для iOS и Android, готовые к тестам", "iOS and Android builds ready for testing")),
 ("Testing", 9, 10, ("Go / no-go", "Go / no-go"),
  ("Доказать, что продукт можно показать детям", "Prove the product is fit to show to children"),
  [("PM", ("Ведёт чек-листы и приоритет багов", "Runs checklists and bug priorities")),
   ("Safety eng", ("Red teaming: 300 запросов на критичную категорию", "Red teaming: 300 prompts per critical category")),
   ("iOS + Android", ("Проверяют устройства и слабый интернет, чинят баги", "Test devices and weak internet, fix bugs")),
   ("Design", ("Проводит UX-тесты со взрослыми коллегами", "Runs UX tests with adult colleagues")),
   ("CTO", ("Подтверждает техническую готовность и приватность", "Signs off technical readiness and privacy")),
   ("CEO", ("Принимает решение go / no-go", "Makes the go / no-go decision"))],
  ("Отчёт о готовности", "Readiness report")),
 ("Release", 11, 12, ("Go / iterate / stop", "Go / iterate / stop"),
  ("Провести пилот и решить судьбу продукта", "Run the pilot and decide the product's future"),
  [("iOS + Android", ("Раздают сборки: TestFlight и закрытый тест в Google Play", "Ship builds via TestFlight and Google Play closed testing")),
   ("PM", ("Запускает 3–5 семей, через 2–3 дня остальных", "Starts 3–5 families, the rest 2–3 days later")),
   ("Design", ("Наблюдает за сессиями по 15–20 минут рядом с родителем", "Observes 15–20 minute sessions with a parent present")),
   ("Backend", ("Дежурит и может отключить ИИ без согласований", "Is on call and can switch the AI off without approval")),
   ("CTO", ("Отвечает за инциденты", "Owns incidents")),
   ("CEO", ("Решает по отчёту: что узнали и сколько стоит ребёнок в месяц", "Decides from the report: findings and cost per child per month"))],
  ("Отчёт, ретро и решение", "Report, retro and decision")),
]

# A accountable, R does the work, C consulted, I informed
RACI = [
 (("CEO", "CEO"), "ACIAA"), (("CTO", "CTO"), "CRARR"), (("PM", "PM"), "RARRR"), (("UI/UX-дизайнер", "UI/UX designer"), "CRRRR"),
 (("iOS-инженер", "iOS engineer"), "CCRRR"), (("Android-инженер", "Android engineer"), "CCRRR"),
 (("Инженер: backend", "Engineer: backend"), "CCRRR"), (("Инженер: safety", "Engineer: safety"), "CCRRR"),
 (("Родители и дети", "Parents, children"), "CCIIC"), (("Юрист, психолог", "Lawyer, psychologist"), "CCCCC"),
]
RL = {"A": ("принимает решение", "accountable"), "R": ("делает", "does the work"), "C": ("консультирует", "consulted"), "I": ("в курсе", "informed")}

MOSCOW = [
 ("Must", ("без этого не выпускаем", "no release without it"), [("Чат голосом и текстом", "Voice and text chat"), ("Ответы под возраст", "Age-appropriate answers"), ("Фильтр на входе и выходе", "Input and output filter"), ("Согласие родителя", "Parental consent"), ("Удаление данных", "Data deletion"), ("Кнопка «Пожаловаться»", "Report button")]),
 ("Should", ("если успеваем", "if time allows"), [("История для родителя", "History for the parent"), ("Лимит времени", "Time limit")]),
 ("Could", ("после пилота", "after the pilot"), [("Персонаж", "A character"), ("Сказки", "Stories"), ("Викторины", "Quizzes")]),
 ("Won't", ("не в этой версии", "not in this version"), [("Оплата и реклама", "Payments and ads"), ("Генерация картинок", "Image generation"), ("Соцфункции", "Social features")]),
]
CUT = [("История чата для родителя", "Chat history for the parent"), ("Лимит времени", "Time limit"), ("Свободный голос → кнопки с готовыми вопросами", "Free voice input → ready-made question buttons")]
NEVER = ("Не режем никогда: фильтры, согласие, удаление данных", "Never cut: filters, consent, data deletion")

GATE = [("0 критичных багов и 0 критичных провалов безопасности", "0 critical bugs and 0 critical safety failures"), ("Crash-free sessions ≥ 99%", "Crash-free sessions ≥ 99%"),
        ("Согласие родителя на каждого ребёнка", "Parental consent for every child"), ("Протокол тревожных сообщений утверждён психологом и юристом", "Distress protocol approved by a psychologist and a lawyer")]
STOP = [
 (("Опасный ответ дошёл до ребёнка", "A harmful answer reached a child"), ("Сразу отключаем ИИ, в тот же день связываемся с родителем", "Switch the AI off at once, contact the parent the same day"), ("Дежурный", "On-call engineer"), "s"),
 (("Утечка данных", "Data leak"), ("Останавливаем пилот, подключаем юриста", "Stop the pilot, involve the lawyer"), ("CTO", "CTO"), "s"),
 (("Ошибка без риска для ребёнка", "A bug with no risk to the child"), ("Исправляем в следующей сборке", "Fix in the next build"), ("PM", "PM"), "g"),
]
DISTRESS = [(("ИИ спокойно поддерживает", "AI responds calmly"), ("Не ставит диагнозов и не ведёт «терапию»", "No diagnosis, no “therapy”")),
            (("Советует взрослого, которому ребёнок доверяет", "Points to an adult the child trusts"), ("Учителя, родственника, врача, а не только родителя", "A teacher, relative or doctor, not only a parent")),
            (("Случай разбирает подготовленный человек", "A trained person reviews the case"), ("Родителю автоматически не пересылаем: иногда опасность исходит из дома", "No automatic forwarding to the parent: sometimes the danger is at home"))]
ETH = [("Участие добровольное, список отказавшихся не видят руководители", "Taking part is voluntary; managers never see who declined"), ("Коллеги не читают диалоги чужих детей", "Colleagues do not read other children's conversations"), ("Ребёнка тоже спрашиваем, и он может остановиться в любой момент", "The child is asked too, and can stop at any moment")]

FEED = [
 (("Ребёнок", "Child"), "k", [(("Поведение", "Behaviour"), ("Вернулся ли сам, где бросил", "Did they come back, where they left")), (("Смайлик после ответа", "Smiley after an answer"), ("Быстрая реакция без чтения", "A quick reaction, no reading needed")), (("«Нарисуй, что узнал»", "“Draw what you learned”"), ("Рисунок показывает, что понял", "The drawing shows what was understood")), (("«Объясни маме»", "“Explain it to mum”"), ("Пересказ проверяет понимание", "Retelling checks understanding"))]),
 (("Родитель", "Parent"), "p", [(("Короткий опрос", "Short survey"), ("Доверие и причины ухода", "Trust and reasons for leaving")), (("5–8 интервью в месяц", "5–8 interviews a month"), ("Почему ведут себя именно так", "Why they behave this way")), (("Отзывы и поддержка", "Reviews and support"), ("Повторяющиеся боли", "Recurring pains")), (("Совет из 10–15 семей", "A council of 10–15 families"), ("Первыми видят новые функции", "First to see new features"))]),
]
PILOT = [(7, ("сами задают вопрос и понимают ответ", "ask a question on their own and understand the answer")), (4, ("возвращаются за неделю без напоминания", "come back within a week without a reminder")), (6, ("родителей хотят оставить приложение", "parents want to keep the app"))]

Q4 = [("Можно ли узнать ребёнка, по одному полю или вместе с другими?", "Can it identify the child, alone or combined with other fields?"), ("Навредит ли утечка?", "Would a leak cause harm?"), ("Защищено ли законом?", "Is it protected by law?"), ("Нужно ли оно нам? Если нет, не собираем", "Do we need it at all? If not, we don't collect it")]
SENS = [("Имя, фото, дата рождения", "Name, photo, date of birth"), ("Запись голоса", "Voice recording"), ("Текст диалога", "Conversation text"), ("Геолокация, школа, адрес", "Location, school, address"), ("Контакты родителя, ID устройства", "Parent contacts, device ID"), ("Здоровье, эмоции, семья", "Health, emotions, family")]
SAFE = [("Доля детей 5–8 лет в общей статистике", "Share of ages 5–8 in overall statistics"), ("Число голосовых запросов за день", "Voice requests per day"), ("Доля тем: «животные — 30%»", "Topic share: “animals — 30%”"), ("Версия приложения", "App version"), ("Среднее время ответа", "Average response time"), ("Число сбоев", "Number of crashes")]
PASS = [(("Аудио", "Audio"), ("Распознать речь", "Recognise speech"), ("Высокий", "High"), ("Удаляем сразу", "Deleted at once"), "h"),
        (("Текст диалога", "Conversation text"), ("Качество и безопасность", "Quality and safety"), ("Высокий", "High"), ("30 дней, с маскированием", "30 days, masked"), "h"),
        (("Возрастная группа в профиле", "Age group in the profile"), ("Адаптировать ответ", "Adapt the answer"), ("Средний", "Medium"), ("Пока есть аккаунт", "While the account exists"), "m"),
        (("Сбои без ID", "Crashes without ID"), ("Стабильность", "Stability"), ("Низкий", "Low"), ("12 месяцев", "12 months"), "l")]
LAW = [(("COPPA, США", "COPPA, US"), ("До 13 лет нужно проверяемое согласие родителя. Голосовой отпечаток — тоже персональные данные.", "Under 13 needs verifiable parental consent. A voiceprint counts as personal data too."), ("Согласие стоит до первого вопроса, аудио не храним", "Consent comes before the first question; audio is not stored")),
       (("Apple 1.3 и 5.1.4", "Apple 1.3 and 5.1.4"), ("В детских приложениях сторонняя аналитика почти закрыта.", "Third-party analytics is mostly off limits in kids' apps."), ("События собираем через свой backend", "Events go through our own backend")),
       (("Apple 5.1.2", "Apple 5.1.2"), ("О передаче личных данных стороннему ИИ нужно сообщить и получить разрешение.", "Sharing personal data with third-party AI needs disclosure and permission."), ("Отдельный экран согласия, маскирование до отправки в LLM, запрет обучения в договоре", "A separate consent screen, masking before the LLM, a no-training contract clause"))]

PIPE = [(("Сбор", "Collect"), ("Свой backend, PostHog self-hosted", "Own backend, self-hosted PostHog")), (("Очистка", "Clean"), ("Microsoft Presidio + свои правила", "Microsoft Presidio + own rules")), (("Хранение", "Store"), ("PostgreSQL, при росте BigQuery", "PostgreSQL, later BigQuery")), (("Анализ", "Analyse"), ("SQL, Python, темы через LLM", "SQL, Python, topics via LLM")), (("Вывод", "Insight"), ("Metabase + интервью", "Metabase + interviews")), (("Решение", "Decide"), ("Decision log, A/B-тест", "Decision log, A/B test"))]
EX = [(("5–6 лет", "Ages 5–6"), 50, "b"), (("7–8 лет", "Ages 7–8"), 20, "a")]
EXS = [(("Причина", "Cause"), ("На интервью видно: малыши не дослушивают длинные ответы", "Interviews show younger children don't listen to long answers")),
       (("Решение", "Decision"), ("Для 5–6 лет максимум 2 предложения и встречный вопрос", "For ages 5–6, two sentences at most plus a question back")),
       (("Проверка", "Check"), ("Цель: снизить уход с 50% до 35%. Для A/B-теста нужно около 170 детей в группе, поэтому до роста аудитории сравниваем версии на интервью", "Goal: cut leaving from 50% to 35%. An A/B test needs about 170 children per group, so until we grow we compare versions in interviews"))]
LEARN = [(("Проценты на 10 детях", "Percentages on 10 children"), ("Считаю детей: 7 из 10", "Count children: 7 out of 10")),
         (("200 тестов «доказывают» безопасность", "200 tests “prove” safety"), ("300 на категорию и повтор после изменений", "300 per category, rerun after changes")),
         (("A/B-тест за 2 недели без трафика", "A 2-week A/B test with no traffic"), ("Сначала расчёт выборки, до этого интервью", "Sample size first, interviews until then")),
         (("Диалоги уходят в LLM без оговорок", "Conversations go to the LLM unmentioned"), ("Маскирование, согласие и условия договора", "Masking, consent and contract terms"))]


def build(i):
    t = lambda p: p[i] if isinstance(p, tuple) else p
    J = "".join
    W = ("Неделя", "Week")[i]; Ws = ("Недели", "Weeks")[i]
    o = {}
    o["kpis"] = J(f'<div class="kpi"><span class="v">{t(v)}</span><span class="d">{t(d)}</span></div>' for v, d in KPIS)
    wk = lambda a, b: f"{W} {a}" if a == b else f"{Ws} {a}–{b}"
    o["gantt"] = J(
        f'<button type="button" class="gr p{n}" id="tab{n}" aria-controls="ph{n}" aria-expanded="false"><span class="gn"><b>{p[0]}</b><small>{wk(p[1], p[2])}</small></span>'
        f'<span class="gt"><i style="left:{(p[1]-1)/12*100:.3f}%;width:{(p[2]-p[1]+1)/12*100:.3f}%">' + ('<u></u>' if n == 3 else '') + f'</i></span><span class="gg">{t(p[3])}</span></button>'
        for n, p in enumerate(PHASES, 1))
    o["phases"] = J(
        f'<article class="ph p{n}" id="ph{n}"><header><h3>{p[0]}</h3><p>{t(p[4])}</p></header><ul>'
        + J(f'<li><span class="who">{w}</span><span>{t(a)}</span></li>' for w, a in p[5])
        + f'</ul><p class="out"><b>{("Результат", "Output")[i]}:</b> {t(p[6])}</p></article>' for n, p in enumerate(PHASES, 1))
    short = ["Init", "Plan", "Dev", "Test", "Pilot"]
    o["raci"] = ('<table class="raci"><thead><tr><th scope="col">' + ("Роль", "Role")[i] + "</th>" + J(f'<th scope="col">{s}</th>' for s in short) + "</tr></thead><tbody>"
        + J(f'<tr><th scope="row">{t(r)}</th>' + J(f'<td><span class="rc {c}" title="{t(RL[c])}">{c}</span></td>' for c in cs) + "</tr>" for r, cs in RACI) + "</tbody></table>")
    o["raci_l"] = J(f'<span><span class="rc {k}">{k}</span> {t(v)}</span>' for k, v in RL.items())
    o["moscow"] = J(f'<div class="mo m{n}"><h3>{k}</h3><small>{t(s)}</small><ul>' + J(f"<li>{t(x)}</li>" for x in xs) + "</ul></div>" for n, (k, s, xs) in enumerate(MOSCOW, 1))
    o["cut"] = "<ol class=\"cut\">" + J(f"<li>{t(x)}</li>" for x in CUT) + f'</ol><p class="never">{t(NEVER)}</p>'
    o["gate"] = "<ul class=\"ok\">" + J(f"<li>{t(x)}</li>" for x in GATE) + "</ul>"
    o["stop"] = J(f'<div class="st {c}"><b>{t(e)}</b><p>{t(a)}</p><span class="who">{("Решает", "Decides")[i]}: {t(w)}</span></div>' for e, a, w, c in STOP)
    o["distress"] = "<ol class=\"steps\">" + J(f"<li><b>{t(a)}</b><span>{t(b)}</span></li>" for a, b in DISTRESS) + "</ol>"
    o["eth"] = "<ul class=\"ok\">" + J(f"<li>{t(x)}</li>" for x in ETH) + "</ul>"
    o["feed"] = J(f'<div class="fd {c}"><h3>{t(h)}</h3><dl>' + J(f"<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>" for a, b in xs) + "</dl></div>" for h, c, xs in FEED)
    o["pilot"] = J(f'<div class="pi"><b>≥ {n} {("из", "of")[i]} 10</b><span class="dots" aria-hidden="true">' + "<i class=\"on\"></i>" * n + "<i></i>" * (10 - n) + f"</span><p>{t(d)}</p></div>" for n, d in PILOT)
    o["q4"] = "<ol class=\"q4\">" + J(f"<li>{t(x)}</li>" for x in Q4) + "</ol>"
    o["sens"] = (f'<div class="sv s"><h3>{("Чувствительные", "Sensitive")[i]}</h3><ul>' + J(f"<li>{t(x)}</li>" for x in SENS) + "</ul></div>"
                 f'<div class="sv g"><h3>{("Нечувствительные, без привязки к ребёнку", "Not sensitive, not linked to a child")[i]}</h3><ul>' + J(f"<li>{t(x)}</li>" for x in SAFE) + "</ul></div>")
    o["m1"] = ("«Я <mark>Алия</mark> из <mark>школы №5</mark>, <em>меня обижают</em>»", "“I'm <mark>Aliya</mark> from <mark>school No. 5</mark>, <em>they bully me</em>”")[i]
    o["m2"] = ("«Я <mark>[ИМЯ]</mark> из <mark>[ШКОЛА]</mark>, <em>меня обижают</em>»", "“I'm <mark>[NAME]</mark> from <mark>[SCHOOL]</mark>, <em>they bully me</em>”")[i]
    o["pass"] = J(f'<div class="pa"><b>{t(a)}</b><span class="lv {c}">{t(l)}</span><span>{t(w)}</span><span class="kp">{t(k)}</span></div>' for a, w, l, k, c in PASS)
    o["law"] = J(f'<div class="la"><h3>{t(a)}</h3><p>{t(b)}</p><p class="so"><b>{("В продукте", "In the product")[i]}:</b> {t(c)}</p></div>' for a, b, c in LAW)
    o["pipe"] = "<ol class=\"pipe\">" + J(f"<li><b>{t(a)}</b><span>{t(b)}</span></li>" for a, b in PIPE) + "</ol>"
    o["ex"] = J(f'<div class="ba"><span>{t(l)}</span><span class="bt"><i class="{c}" style="width:{v}%"></i></span><b>{v}%</b></div>' for l, v, c in EX)
    o["exs"] = "<ol class=\"steps\">" + J(f"<li><b>{t(a)}</b><span>{t(b)}</span></li>" for a, b in EXS) + "</ol>"
    o["learn"] = J(f'<div class="le"><s>{t(a)}</s><b>{t(b)}</b></div>' for a, b in LEARN)
    return o
