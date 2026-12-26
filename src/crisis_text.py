"""Texts and generated blocks for the "Three crises in one quarter" case (training case, sequel to kids_text.py). (Russian, English)."""

T = {
 "title": ("Три кризиса за один квартал: решения PM", "Three Crises in One Quarter: a PM's Decisions"),
 "desc": ("Учебный кейс: болезнь инженера, медленная архитектура и срочное демо для инвесторов.", "Training case: a sick engineer, a slow architecture and a sudden investor demo."),
 "search": ("Кейс продакт-менеджера о кризисах в проекте: болезнь ключевого инженера, медленная архитектура и внезапное демо для инвесторов. Шкала недель, варианты с ценой, план по дням, роли и сигналы для смены плана.",
            "A product manager case study on project crises: a key engineer falls ill, the architecture is too slow and an investor demo appears. Week timeline, options with their price, a day plan, roles and plan-change signals."),
 "home": ("← Портфолио", "← Portfolio"),
 "n_map": ("Картина", "Overview"), "n_ios": ("1. Болезнь", "1. Illness"), "n_arch": ("2. Архитектура", "2. Architecture"), "n_demo": ("3. Демо", "3. Demo"),
 "n_people": ("Согласования", "Alignment"), "n_signals": ("Сигналы", "Signals"), "n_practice": ("Практика", "Practice"),
 "eyebrow": ("Управление рисками · TPM · Series A стартап", "Risk management · TPM · Series A startup"),
 "h1": ("Три кризиса за один квартал", "Three crises in one quarter"),
 "lead": ("Стартап делает ChatGPT для детей. За 12 недель iOS-инженер выпадает на месяц, архитектура оказывается медленной, а CEO назначает демо для инвесторов. Я показала, как реагирую как PM: что меняю, с кем согласую и почему.",
          "A startup is building ChatGPT for kids. Within 12 weeks the iOS engineer is out for a month, the architecture proves slow and the CEO schedules an investor demo. I show how I respond as PM: what I change, who I align with, and why."),
 "note": ("Учебный кейс: ситуации заданы условием, цифры — допущения", "Training case: the situations come from the brief, figures are assumptions"),
 "prev": ("Исходный план запуска: первый кейс →", "The original launch plan: first case →"),
 "h_map": ("Проблемы складываются, поэтому план один на все три", "Problems add up, so one plan covers all three"),
 "s_map": ("Болезнь съедает буфер, поэтому к проблеме с архитектурой запаса уже нет. В квартал помещаются демо и начало пилота. iOS и полный пилот переходят в следующий.",
           "The illness uses up the buffer, so no slack is left when the architecture fails. The quarter fits the demo and the start of the pilot. iOS and the full pilot move to the next one."),
 "h_rule": ("Как принимаю каждое решение", "How I make each decision"),
 "h_ios": ("iOS-инженер заболел на месяц", "The iOS engineer is out for a month"),
 "s_ios": ("Решение: сначала Android. Цель квартала — проверить гипотезу с детьми, а не выпустить две платформы.", "Decision: Android first. The goal of the quarter is to test the idea with children, not to ship two platforms."),
 "h_cap": ("Не хватает не людей, а iOS", "The gap is iOS, not headcount"),
 "cap_note": ("4 инженера × 5 недель разработки. Две недели болезни приходятся на разработку, остальные — на планирование.", "4 engineers × 5 weeks of development. Two weeks of the illness fall in development, the rest in planning."),
 "h_who1": ("Кто что делает теперь", "Who does what now"),
 "h_arch": ("Архитектура не тянет по скорости", "The architecture is too slow"),
 "s_arch": ("Решение: измерить всю цепочку и заменить одно узкое место. В пилоте около 10 детей, поэтому важна скорость ответа, а не большая нагрузка.", "Decision: measure the whole chain and replace one bottleneck. The pilot has about 10 children, so response time matters, not heavy load."),
 "h_chain": ("Путь ответа: ищем самый медленный этап", "The answer's path: find the slowest step"),
 "chain_note": ("Цель: ребёнок слышит начало ответа не позже чем через 3 секунды в 95% случаев. Среднее время не подходит: оно прячет самые долгие ответы.", "Target: in 95% of cases the child hears the answer start within 3 seconds. An average won't do: it hides the slowest answers."),
 "h_days": ("План на 11 рабочих дней", "The 11-working-day plan"),
 "h_trap": ("Ловушка быстрого решения", "The trap in the quick fix"),
 "bad_h": ("Озвучивать, пока LLM пишет", "Speak while the LLM is writing"), "bad_t": ("Быстро, но ребёнок может услышать непроверенный текст", "Fast, but the child may hear unchecked text"),
 "good_h": ("Проверять и озвучивать по предложению", "Check and speak one sentence at a time"), "good_t": ("Ответ начинается раньше, и каждое слово прошло фильтр", "The answer starts sooner and every word has passed the filter"),
 "h_demo": ("Внезапное демо для инвесторов", "A sudden investor demo"),
 "s_demo": ("Решение: один узкий сценарий на Android, а iOS переносим. Новые люди в последние недели замедляют команду, сокращение scope ускоряет.", "Decision: one narrow scenario on Android, and iOS moves out. New people slow a team down in the final weeks; a smaller scope speeds it up."),
 "h_ask": ("Четыре вопроса CEO в первый день", "Four questions for the CEO on day one"),
 "h_scn": ("Сценарий на 3–5 минут", "A 3–5 minute scenario"),
 "h_freeze": ("Неделя демо", "Demo week"),
 "h_not": ("Чего не делаем", "What we don't do"),
 "h_msg": ("Сообщение CEO", "Message to the CEO"),
 "msg": ("К демо успеваем с одним сценарием на Android. Цена: iOS переходит на следующий квартал, а пилот начнётся на неделе 12 с 3–5 семей. Главный риск — скорость ответа, результат тестов будет в понедельник. Если они не пройдут, покажем предыдущую стабильную сборку. Подтвердите, пожалуйста, до завтра 12:00: переносим iOS?",
         "We can make the demo with one scenario on Android. The price: iOS moves to the next quarter, and the pilot starts in week 12 with 3–5 families. The main risk is response time; test results arrive on Monday. If they fail, we show the previous stable build. Could you please confirm by 12:00 tomorrow: do we move iOS?"),
 "h_opts": ("Варианты и цена", "Options and their price"), "chosen": ("Выбираю", "My choice"),
 "why": ("Почему", "Why"),
 "h_people": ("С кем и что согласую", "Who I align with, and on what"),
 "s_people": ("CTO узнаёт первым, чтобы к CEO я пришла с проверенными вариантами.", "The CTO hears first, so I bring the CEO options that have been checked."),
 "h_signals": ("Сигналы: когда меняем план", "Signals: when the plan changes"),
 "s_signals": ("Договариваемся заранее, чтобы не спорить в момент стресса.", "Agreed in advance, so nobody argues under stress."),
 "h_practice": ("Что обычно случается на практике", "What tends to happen in practice"),
 "s_practice": ("План редко ломается один раз. Вот к чему готовлюсь заранее.", "Plans rarely break only once. This is what I prepare for."),
 "foot": ("Учебный кейс. Команда: iOS-, Android- и два generalist-инженера, UI/UX-дизайнер, CEO, CTO, PM.", "Training case. Team: iOS, Android and two generalist engineers, a UI/UX designer, CEO, CTO, PM."),
}

KPIS = [(("3 кризиса", "3 crises"), ("один общий план", "one shared plan")),
        (("10% → 40%", "10% → 40%"), ("потеря всей команды и потеря iOS", "capacity lost: whole team vs iOS")),
        (("11 дней", "11 days"), ("на замену узкого места с тестами", "to replace the bottleneck, tests included")),
        (("0 пропусков", "0 skipped"), ("тестов безопасности ради скорости", "safety tests for the sake of speed"))]

# rows: label, [(from, to, class, text)] in weeks (fractions allowed)
MAP = [
 (("iOS", "iOS"), [(1, 5, "x", ("Болеет", "Ill")), (5, 8, "ios", ("Догоняет", "Catches up")), (8, 12, "off", ("Пауза", "Paused"))]),
 (("Android и backend", "Android, backend"), [(3, 8, "dev", ("Разработка", "Development"))]),
 (("Архитектура", "Architecture"), [(8, 10.2, "arch", ("Замена", "Replace"))]),
 (("Демо", "Demo"), [(10, 11, "demo", ("Демо", "Demo"))]),
 (("Пилот", "Pilot"), [(11, 12, "pil", ("Пилот", "Pilot"))]),
]
MAPN = [("x", ("Недели 2–5: инженер болеет", "Weeks 2–5: engineer is ill")), ("arch", ("Недели 9–10: меняем узкое место, тесты до понедельника недели 11", "Weeks 9–10: replace the bottleneck, tests until Monday of week 11")),
        ("demo", ("Пятница недели 11: демо", "Friday of week 11: demo")), ("pil", ("Неделя 12: первые 3–5 семей", "Week 12: first 3–5 families")), ("ios", ("Недели 6–8: iOS догоняет, затем пауза до следующего квартала", "Weeks 6–8: iOS catches up, then pauses until next quarter"))]
RULE = [(("Факты", "Facts"), ("Что сломалось и что от этого зависит", "What broke and what depends on it")), (("Варианты", "Options"), ("Два-три, у каждого своя цена", "Two or three, each with a price")),
        (("Решение", "Decision"), ("Один ответственный и запись причины", "One owner and a written reason")), (("Пересмотр", "Review"), ("Дата или сигнал, когда меняем план", "A date or signal that changes the plan"))]

OPT_IOS = [(("Ждать", "Wait"), ("iOS сдвигает весь проект", "iOS delays the whole project"), 0), (("Подрядчик сразу", "Contractor now"), ("Деньги и 1–2 недели на вход", "Money and 1–2 weeks to get up to speed"), 0),
           (("Кроссплатформа", "Cross-platform"), ("Меняем стек из-за временной проблемы", "A new stack for a temporary problem"), 0), (("Сначала Android", "Android first"), ("iOS позже и с меньшим scope", "iOS comes later with a smaller scope"), 1)]
WHY_IOS = ("Тестовые Android-телефоны для семей с iPhone дешевле месяца задержки. Подрядчика подбираем параллельно. Если почти у всех семей iPhone, подключаем его сразу.",
           "Test Android phones for iPhone families cost less than a month of delay. We line up a contractor in parallel. If almost every family uses iPhone, the contractor starts at once.")
WHO_IOS = [(("Android-инженер", "Android engineer"), ("Делает первую полную версию", "Builds the first full version")), (("Generalist: backend", "Generalist: backend"), ("Держит логику на сервере, чтобы iOS был тоньше", "Keeps logic on the server so iOS stays thin")),
           (("Generalist: safety", "Generalist: safety"), ("Сначала фильтры. Историю чата и лимит времени убираем, это время идёт на каркас iOS", "Filters come first. Chat history and the time limit are cut, and that time goes to an iOS skeleton")),
           (("Дизайнер", "Designer"), ("Сначала экраны Android, потом адаптация под iOS", "Android screens first, then the iOS version")), (("iOS-инженер", "iOS engineer"), ("Выздоравливает. Не звоним и не просим помочь", "Recovers. No calls, no requests for help"))]

CHAIN = [("Речь → текст", "Speech → text"), ("Фильтр", "Filter"), ("LLM", "LLM"), ("Фильтр", "Filter"), ("Озвучка", "Voice")]
OPT_ARCH = [(("Настроить текущее", "Tune what we have"), ("Хватит, если причина в настройках", "Enough if the cause is configuration"), 0), (("Заменить узкое место", "Replace the bottleneck"), ("Меняем один этап, остальное работает", "One step changes, the rest keeps working"), 1),
            (("Переписать всё", "Rewrite everything"), ("Новые баги на этапе тестов", "New bugs in the middle of testing"), 0)]
WHY_ARCH = ("Полная переделка оправдана, только если замеры докажут: цель недостижима даже после замены одного этапа. Обсуждаем цифры, а не автора решения.",
            "A full rewrite is justified only if measurements prove the target is out of reach even after replacing one step. We discuss numbers, not the author of the design.")
DAYS = [(3, ("1–3", "1–3"), ("Замеры и эксперимент", "Measure and try"), "d1"), (1, ("4", "4"), ("Решение CTO", "CTO decides"), "d2"), (5, ("5–9", "5–9"), ("Замена за feature flag", "Replace behind a feature flag"), "d3"), (2, ("10–11", "10–11"), ("Тесты скорости и безопасности", "Speed and safety tests"), "d4")]

ASK = [("Какая дата?", "What date?"), ("Кто придёт?", "Who is coming?"), ("В чём инвесторы должны убедиться?", "What must investors be convinced of?"), ("Что им уже обещали?", "What have they been promised?")]
OPT_DEMO = [(("Всё сразу", "Everything at once"), ("Переработки и риск сорвать и демо, и пилот", "Overtime, and both demo and pilot at risk"), 0), (("Отложить пилот", "Postpone the pilot"), ("В этом квартале нет данных от детей", "No data from children this quarter"), 0),
            (("Узкий сценарий", "One narrow scenario"), ("iOS уходит в следующий квартал", "iOS moves to the next quarter"), 1)]
SCN = [("Ребёнок спрашивает голосом", "The child asks by voice"), ("ИИ отвечает под возраст", "The AI answers for that age"), ("На опасный вопрос — безопасный ответ", "A risky question gets a safe answer"), ("Родитель даёт согласие и может удалить данные", "The parent gives consent and can delete data")]
FREEZE = [(("Понедельник", "Monday"), ("Тесты прошли — новая сборка. Не прошли — прежняя стабильная. Замораживаем.", "Tests passed: the new build. Failed: the previous stable one. Freeze.")),
          (("Вторник–четверг", "Tuesday–Thursday"), ("Две репетиции, 50 неожиданных вопросов, второе устройство, другой интернет, видео с подписью «запись»", "Two rehearsals, 50 unexpected questions, a second device, another network, a video labelled “recording”")),
          (("Пятница", "Friday"), ("CEO рассказывает, CTO отвечает на техвопросы, PM ведёт сценарий", "The CEO presents, the CTO takes technical questions, the PM runs the scenario"))]
NOT = [("Не выводим ребёнка на сцену: вопросы задаёт взрослый", "No child on stage: an adult asks the questions"), ("Не показываем диалоги реальных детей", "No real children's conversations"), ("Не выдаём макет за работающую функцию", "No mock-up passed off as a working feature"), ("Не пропускаем тесты безопасности", "No skipped safety tests")]

PEOPLE = [
 ("CEO", ("Одна платформа, резерв на подрядчика", "One platform, contractor budget"), ("Сдвиг срока", "The date change"), ("Цель демо, обещания, перенос iOS", "Demo goal, promises, moving iOS")),
 ("CTO", ("Распределение работы и доступы Apple", "Work split and Apple access"), ("Техническое решение", "The technical choice"), ("Готовность сборки", "Build readiness")),
 (("Инженеры", "Engineers"), ("Что меняется и что больше не делаем", "What changes and what we stop doing"), ("Замеры и план замены", "Measurements and the swap plan"), ("Дата заморозки", "The freeze date")),
 (("Дизайнер", "Designer"), ("Порядок экранов", "Order of screens"), ("Экран ожидания: персонаж «думает»", "Waiting screen: a “thinking” character"), ("Сценарий показа", "The demo scenario")),
 (("Родители", "Parents"), ("Телефоны для теста", "Test phones"), ("Новая дата начала", "The new start date"), ("Пилот начнётся после демо", "The pilot starts after the demo")),
]
SIG = [(("Конец недели 5", "End of week 5"), ("iOS-инженер не вернулся", "The iOS engineer is not back"), ("Подрядчик или только Android", "Contractor or Android only"), "CEO + CTO"),
       (("День 4 замеров", "Day 4 of measuring"), ("Причина задержки не найдена", "The cause is not found"), ("Замену откладываем, сдвигаем пилот", "Postpone the swap, move the pilot"), "CTO + PM"),
       (("Понедельник недели 11", "Monday of week 11"), ("Тесты новой сборки не прошли", "The new build failed its tests"), ("На демо идёт прежняя сборка", "The demo uses the previous build"), "PM + CTO"),
       (("В любой день", "Any day"), ("Критичный провал безопасности", "A critical safety failure"), ("Детям не выдаём, даже если демо завтра", "Children don't get it, even with the demo tomorrow"), "PM + CTO")]
PRAC = [
 ("p1", ("Болезнь", "Illness"), [(("«Месяц» становится шестью неделями", "“A month” becomes six weeks"), ("Планирую по худшему сроку", "Plan for the worst date")), (("Доступ к Apple был у одного человека", "Only one person had Apple access"), ("Второй администратор у ключевых доступов", "A second admin on key accounts")), (("Команда спрашивает о диагнозе", "The team asks about the diagnosis"), ("Говорю о сроках, а не о здоровье", "Talk about dates, not health"))]),
 ("p4", ("Архитектура", "Architecture"), [(("Быстрее, но дороже", "Faster but more expensive"), ("Рядом со скоростью считаю цену диалога", "Track cost per conversation next to speed")), (("Падает LLM-провайдер", "The LLM provider goes down"), ("Запасная модель с теми же тестами безопасности", "A backup model with the same safety tests")), (("Автор защищает своё решение", "The author defends the design"), ("Разбор без виноватых, по замерам", "A blameless review based on data"))]),
 ("p2", ("Демо", "Demo"), [(("Дату переносят на неделю раньше", "The date moves a week earlier"), ("Всегда есть сборка, которую можно показать", "Always keep a showable build")), (("Временный код остаётся навсегда", "Temporary code stays forever"), ("Помечаю и ставлю дату удаления", "Tag it and set a removal date")), (("Приходит список новых идей", "A list of new ideas arrives"), ("Идеи в backlog, пилот не меняем", "Ideas go to the backlog, the pilot stays"))]),
]


def build(i):
    t = lambda p: p[i] if isinstance(p, tuple) else p
    J = "".join
    o = {}
    o["kpis"] = J(f'<div class="kpi"><span class="v">{t(v)}</span><span class="d">{t(d)}</span></div>' for v, d in KPIS)
    o["map"] = ('<div class="mr mh"><span></span><span class="mw">' + J(f"<i>{n}</i>" for n in range(1, 13)) + "</span></div>"
        + J(f'<div class="mr"><b>{t(l)}</b><span class="mt">' + J(f'<i class="{c}" style="left:{a/12*100:.2f}%;width:{(b-a)/12*100:.2f}%"><span>{t(x)}</span></i>' for a, b, c, x in xs) + "</span></div>" for l, xs in MAP))
    o["mapn"] = J(f'<li><i class="{c}"></i>{t(x)}</li>' for c, x in MAPN)
    o["rule"] = J(f"<li><b>{t(a)}</b><span>{t(b)}</span></li>" for a, b in RULE)
    opts = lambda xs: '<div class="opts">' + J(f'<div class="op{" on" if k else ""}">' + (f'<small>{t(T["chosen"])}</small>' if k else "") + f"<b>{t(a)}</b><p>{t(b)}</p></div>" for a, b, k in xs) + "</div>"
    o["o1"], o["o2"], o["o3"] = opts(OPT_IOS), opts(OPT_ARCH), opts(OPT_DEMO)
    o["w1"], o["w2"] = t(WHY_IOS), t(WHY_ARCH)
    cap = lambda lab, tot, lost, pct: (f'<div class="cp"><div><span>{lab}</span><b>−{pct}%</b></div><span class="cells" aria-hidden="true">' + "<i></i>" * (tot - lost) + '<i class="l"></i>' * lost + "</span></div>")
    o["cap"] = cap(("Вся команда: 2 из 20 инженеро-недель", "Whole team: 2 of 20 engineer-weeks")[i], 20, 2, 10) + cap(("iOS: 2 из 5 недель", "iOS: 2 of 5 weeks")[i], 5, 2, 40)
    o["who1"] = J(f'<div class="wh"><b>{t(a)}</b><span>{t(b)}</span></div>' for a, b in WHO_IOS)
    o["chain"] = "<ol class=\"chain\">" + J(f'<li{" class=f" if n in (1, 3) else ""}>{t(x)}</li>' for n, x in enumerate(CHAIN)) + "</ol>"
    o["days"] = J(f'<div class="dy {c}" style="flex:{n}"><b>{("День", "Day")[i] if n == 1 else ("Дни", "Days")[i]} {t(d)}</b><span>{t(x)}</span></div>' for n, d, x, c in DAYS)
    o["ask"] = J(f"<li>{t(x)}</li>" for x in ASK)
    o["scn"] = J(f"<li><b>{t(x)}</b></li>" for x in SCN)
    o["freeze"] = J(f"<li><b>{t(a)}</b><span>{t(b)}</span></li>" for a, b in FREEZE)
    o["nots"] = J(f"<li>{t(x)}</li>" for x in NOT)
    heads = [t(T["n_ios"]), t(T["n_arch"]), t(T["n_demo"])]
    o["people"] = ('<div class="pp ph0"><span></span>' + J(f'<b class="h{n}">{h}</b>' for n, h in enumerate(heads, 1)) + "</div>"
        + J(f'<div class="pp"><b>{t(r[0])}</b>' + J(f'<span data-h="{heads[n]}" class="h{n+1}">{t(r[n+1])}</span>' for n in range(3)) + "</div>" for r in PEOPLE))
    o["sig"] = J(f'<div class="sg"><span class="wn">{t(a)}</span><b>{t(b)}</b><span class="ar" aria-hidden="true">→</span><span>{t(c)}</span><span class="who">{w}</span></div>' for a, b, c, w in SIG)
    o["prac"] = J(f'<div class="pc {c}"><h3>{t(h)}</h3>' + J(f"<div><b>{t(a)}</b><p>{t(b)}</p></div>" for a, b in xs) + "</div>" for c, h, xs in PRAC)
    return o
