# Texts for the Jabu Impact x Effort prioritisation case (jabu_prio.src.html -> jabu-prioritization.html + en/jabu-prioritization.html).
# Tasks, Job Stories and Story Points come from jabu_sprint_text.TASKS (the Medium-level sprint backlog), so both cases stay in sync.
# Each key is used in jabu_prio.src.html as {{key}}. Value: (Russian, English). Edit here, then run: python3 src/build.py
import json
from html import escape as e
from jabu_sprint_text import TASKS, DAYS

T = {
    "title": ("Приоритизация Impact × Effort в Jira · Jabu (YC S21) — Томирис (Гулсара) Жайлаубеккызы",
              "Impact × Effort prioritisation in Jira · Jabu (YC S21) — Tomiris (Gulsara) Zhailaubekkyzy"),
    "desc": ("Учебный кейс: 19 Discovery-задач спринта Jabu перенесены в бэклог Jira, у каждой Story Points и Impact 1–5, приоритет по Impact / Effort и матрица Impact × Effort.",
             "Training case: 19 Discovery sprint tasks for Jabu moved into a Jira backlog, each with Story Points and Impact 1–5, priority by Impact / Effort, and an Impact × Effort matrix."),
    "nav_label": ("Разделы кейса", "Case sections"),
    "nav_back": ("← Все проекты", "← All projects"),
    "nav_scale": ("Шкалы", "Scales"),
    "nav_jira": ("Jira", "Jira"),
    "nav_matrix": ("Матрица", "Matrix"),
    "nav_map": ("Карта", "Map"),
    "nav_plan": ("От ранга к плану", "Rank to plan"),
    "nav_dec": ("Решения", "Decisions"),
    "eyebrow": ("Учебный кейс · Product Discovery · уровень Hard", "Training case · Product Discovery · Hard level"),
    "h1": ("Приоритизация Discovery-бэклога <span>· Jabu, YC S21</span>", "Prioritising the Discovery backlog <span>· Jabu, YC S21</span>"),
    "lead": ("Продолжение кейса про недельный Discovery-спринт для Jabu — B2B-доставки продуктов в магазины у дома в Намибии, Замбии и ЮАР. "
             "Я перенесла все 19 задач в бэклог Jira, оценила каждую по Effort (Story Points) и Impact (1–5), расставила приоритеты по Impact / Effort "
             "и проверила, где этот метод ошибается для задач с зависимостями.",
             "A follow-up to the one-week Discovery sprint case for Jabu, B2B grocery delivery to neighbourhood stores in Namibia, Zambia and South Africa. "
             "I moved all 19 tasks into a Jira backlog, scored each by Effort (Story Points) and Impact (1–5), set priorities by Impact / Effort, "
             "and checked where the method goes wrong for tasks with dependencies."),
    "note": ("Учебный план, а не работа внутри Jabu. Бэклог Jira ниже — интерактивная имитация, а не скриншот рабочего пространства.",
             "A study plan, not work inside Jabu. The Jira backlog below is an interactive mock-up, not a screenshot of a real workspace."),
    "prev": ("← Предыдущий шаг: бэклог спринта", "← Previous step: the sprint backlog"),
    "csv": ("CSV для импорта в Jira", "CSV for Jira import (RU)"),
    "k1_e": ("Задач", "Tasks"), "k1_v": ("19", "19"), "k1_d": ("перенесены в бэклог Jira", "moved into the Jira backlog"),
    "k2_e": ("Effort", "Effort"), "k2_v": ("62 SP", "62 SP"), "k2_d": ("по шкале 1 · 2 · 3 · 5 · 8", "on the 1 · 2 · 3 · 5 · 8 scale"),
    "k3_e": ("Highest", "Highest"), "k3_d": ("Impact / Effort ≥ 1,5", "Impact / Effort ≥ 1.5"),
    "k4_e": ("Режем первыми", "Cut first"), "k4_d": ("если ёмкость команды упадёт на 20%", "if team capacity drops by 20%"),

    "sc_h": ("Шкалы оценки", "Scoring scales"),
    "sc_p": ("Impact — это не ценность для бизнеса вообще, а вклад задачи в решение спринта: подтвердить или закрыть гипотезы H1–H3 о метрике M1 repeat rate. "
             "Effort — Story Points из прошлого шага: объём, неопределённость и зависимости.",
             "Impact is not business value in general but the task’s contribution to the sprint decision: confirm or kill hypotheses H1–H3 about the M1 repeat rate. "
             "Effort is the Story Points from the previous step: volume, uncertainty and dependencies."),
    "th_imp": ("Impact", "Impact"), "th_mean": ("Значение", "Meaning"), "th_test": ("Проверочный вопрос", "Test question"),
    "pr_h": ("Приоритет в Jira", "Priority in Jira"),
    "th_ratio": ("Impact / Effort", "Impact / Effort"), "th_prio": ("Приоритет", "Priority"), "th_n": ("Задач", "Tasks"),
    "pr_note": ("При равном соотношении выше стоит задача с бо́льшим Impact, затем — с меньшим Effort.",
                "On a tie, the task with higher Impact ranks first, then the one with lower Effort."),

    "jr_h": ("Бэклог в Jira", "The backlog in Jira"),
    "jr_p": ("Все 19 задач заведены как Task в одном спринте. Story Points — стандартное поле, Impact — пользовательское поле (число 1–5), "
             "приоритет выставлен по Impact / Effort, а порядок в бэклоге (rank) — по тому же соотношению. Эпики — гипотезы H1–H3. "
             "Нажмите на задачу, чтобы открыть карточку; переключите сортировку, чтобы сравнить ранг с порядком выполнения.",
             "All 19 tasks are Tasks in one sprint. Story Points is the standard field, Impact is a custom field (number 1–5), "
             "priority is set by Impact / Effort, and the backlog order (rank) follows the same ratio. Epics are hypotheses H1–H3. "
             "Tap a task to open its card; switch the sort to compare rank with execution order."),
    "jr_mock": ("Интерактивная имитация интерфейса", "Interactive mock-up of the interface"),
    "jr_proj": ("Проекты / Jabu Discovery", "Projects / Jabu Discovery"),
    "jr_title": ("Бэклог", "Backlog"),
    "jr_search": ("Поиск по бэклогу", "Search the backlog"),
    "jr_all": ("Все", "All"),
    "jr_sort": ("Сортировка", "Sort"),
    "jr_s_rank": ("Ранг: Impact / Effort", "Rank: Impact / Effort"),
    "jr_s_day": ("Порядок выполнения", "Execution order"),
    "jr_s_sp": ("Story Points", "Story Points"),
    "jr_sprint": ("JABU Спринт 1 · Discovery", "JABU Sprint 1 · Discovery"),
    "jr_issues": ("задач", "issues"),
    "jr_empty": ("Ничего не найдено", "Nothing found"),
    "jr_close": ("Закрыть", "Close"),

    "mx_h": ("Матрица Impact / Effort", "Impact / Effort matrix"),
    "mx_p": ("Та же оценка отдельно от Jira: Job Story, Impact, Effort и их отношение, по убыванию. Значения посчитаны скриптом, а не вручную.",
             "The same scoring outside Jira: Job Story, Impact, Effort and their ratio, descending. The values are computed by a script, not by hand."),
    "th_rank": ("#", "#"), "th_js": ("Job Story", "Job Story"), "th_eff": ("Effort", "Effort"), "th_why": ("Почему такой Impact", "Why this Impact"),

    "mp_h": ("Карта Impact × Effort", "Impact × Effort map"),
    "mp_p": ("Четыре зоны: быстрые победы (высокий Impact, Effort ≤ 3), крупные ставки (высокий Impact, Effort ≥ 5), "
             "мелкие задачи и дорогие задачи с низкой отдачей. Высокий Impact — 4 и 5.",
             "Four zones: quick wins (high Impact, Effort ≤ 3), big bets (high Impact, Effort ≥ 5), "
             "fill-ins, and costly low-return tasks. High Impact means 4 or 5."),
    "z_qw": ("Быстрые победы", "Quick wins"), "z_bb": ("Крупные ставки", "Big bets"),
    "z_fi": ("Мелкие задачи", "Fill-ins"), "z_mp": ("Дорого и мало отдачи", "Costly, low return"),
    "ax_i": ("Impact ↑", "Impact ↑"), "ax_e": ("Effort (SP) →", "Effort (SP) →"),

    "pl_h": ("От ранга к плану: где Impact × Effort ошибается", "From rank to plan: where Impact × Effort goes wrong"),
    "pl_p": ("Метод оценивает отдачу на один Story Point, но не видит зависимостей. Поэтому ранг в Jira отвечает на вопрос «что ценнее на единицу усилий», "
             "а порядок работ по-прежнему задаёт критический путь. Ниже — три места, где эти ответы расходятся, и что я с этим сделала.",
             "The method scores return per Story Point but cannot see dependencies. So the Jira rank answers “what is worth more per unit of effort”, "
             "while the order of work is still set by the critical path. Below are three places where these answers diverge and what I did about it."),
    "cut_h": ("Что режем, если ёмкость упадёт на 20% (−12 SP)", "What we cut if capacity drops by 20% (−12 SP)"),
    "cut_p": ("Идём снизу ранга и пропускаем задачи критического пути — без них спринт не даст решения.",
              "We go from the bottom of the rank and skip critical-path tasks — without them the sprint gives no decision."),
    "th_task": ("Задача", "Task"), "th_dec": ("Решение", "Decision"),
    "dc_h": ("Как принимались решения", "How decisions were made"),
    "foot": ("Учебный кейс курса Product Management. Jabu — реальная компания из Y Combinator (S21), но задачи, оценки и приоритеты здесь — мой учебный план, а не данные компании. "
             "Jira — товарный знак Atlassian; макет на странице не связан с Atlassian.",
             "Training case from a Product Management course. Jabu is a real Y Combinator company (S21), but the tasks, estimates and priorities here are my study plan, not company data. "
             "Jira is a trademark of Atlassian; the mock-up on this page is not affiliated with Atlassian."),
}

IMPACT = [
    (5, ("Без задачи решение по гипотезам в пятницу невозможно", "Without it, no hypothesis decision on Friday"),
        ("Если её убрать, спринт закончится без ответа «да / нет»?", "If we drop it, does the sprint end without a yes / no?")),
    (4, ("Даёт прямые доказательства за или против гипотезы", "Gives direct evidence for or against a hypothesis"),
        ("Меняет ли её результат решение по H1, H2 или H3?", "Can its result change the decision on H1, H2 or H3?")),
    (3, ("Снижает риск или готовит важный вход для другой задачи", "Reduces a risk or prepares a key input for another task"),
        ("Станет ли без неё другая задача заметно хуже?", "Would another task get noticeably worse without it?")),
    (2, ("Ускоряет работу команды или улучшает качество", "Speeds the team up or improves quality"),
        ("Это про «как», а не про «что решаем»?", "Is it about “how”, not “what we decide”?")),
    (1, ("Коммуникация, полезно, но необязательно", "Communication; useful but optional"),
        ("Спринт обойдётся без неё без потерь для решения?", "Can the sprint do without it, losing nothing for the decision?")),
]

PRIO = [(1.5, "Highest"), (1.25, "High"), (1.0, "Medium"), (0.6, "Low"), (0.0, "Lowest")]
PRIO_RANGE = {"Highest": ("≥ 1,5", "≥ 1.5"), "High": ("1,25–1,49", "1.25–1.49"), "Medium": ("1,0–1,24", "1.0–1.24"),
              "Low": ("0,6–0,99", "0.6–0.99"), "Lowest": ("< 0,6", "< 0.6")}

# task id -> (Impact, why)
SCORES = {
    "PM-1": (5, ("Без заранее записанных правил выбор в пятницу будет по впечатлениям; от неё зависят все задачи.",
                 "Without rules written upfront, Friday’s choice is by impression; every task depends on it.")),
    "PM-2": (5, ("Единственная проверка H1 на реальных данных и источник сегментов для рекрутинга.",
                 "The only test of H1 on real data and the source of recruiting segments.")),
    "PM-3": (4, ("Показывает, где магазины теряются в кредите; без неё прототип H2 делается вслепую.",
                 "Shows where stores drop off in credit; without it the H2 prototype is built blind.")),
    "PM-4": (4, ("Отсекает уже известные причины оттока до интервью — интервью тратятся на новое.",
                 "Filters out known churn reasons before interviews, so interviews go to what is new.")),
    "PM-5": (3, ("Закрывает риск осуществимости H3, но не даёт данных о спросе.",
                 "Removes the feasibility risk for H3 but gives no data on demand.")),
    "PM-6": (3, ("Ускоряет старт спринта 2, но на решение этой недели не влияет.",
                 "Speeds up the start of sprint 2 but does not affect this week’s decision.")),
    "PM-7": (4, ("Превращает находки в решение и decision log — это и есть результат спринта.",
                 "Turns findings into a decision and a decision log — the sprint’s actual output.")),
    "UXR-1": (4, ("Качество гайда определяет качество всех интервью.", "The guide’s quality sets the quality of every interview.")),
    "UXR-2": (4, ("Без респондентов нет интервью, но сама задача доказательств не даёт.",
                  "No respondents, no interviews — but the task itself produces no evidence.")),
    "UXR-3": (5, ("Главный источник доказательств сразу по трём гипотезам.", "The main source of evidence for all three hypotheses.")),
    "UXR-4": (4, ("Проверяет реакцию на решения H1–H3 до разработки.", "Tests the reaction to H1–H3 solutions before any build.")),
    "UXR-5": (5, ("Сводит все данные в ответ «да / нет» по каждой гипотезе.", "Turns all data into a yes / no for each hypothesis.")),
    "D-1": (3, ("Даёт карту барьеров в текущем флоу, но без голоса клиентов.", "Maps barriers in the current flow, but without the customers’ voice.")),
    "D-2": (2, ("Дизайнер слышит клиентов сам — меньше потерь при передаче, но новых данных нет.",
                "The designer hears customers first-hand — less lost in handover, but no new data.")),
    "D-3": (3, ("Стимул для концепт-теста H2; ценность зависит от воронки PM-3.", "Stimulus for the H2 concept test; its value depends on the PM-3 funnel.")),
    "D-4": (3, ("Стимул для концепт-теста H3; H3 частично проверяют PM-5 и интервью.", "Stimulus for the H3 concept test; PM-5 and interviews partly cover H3.")),
    "D-5": (4, ("Стимул для H1 — гипотезы с наибольшим ICE.", "Stimulus for H1, the hypothesis with the highest ICE.")),
    "D-6": (1, ("Помогает презентации, на решение не влияет.", "Helps the presentation; does not affect the decision.")),
    "D-7": (2, ("Позволяет тестировать прототипы в магазине без интернета.", "Lets us test prototypes in a store with no internet.")),
}

CRIT = {"PM-1", "UXR-1", "UXR-2", "UXR-3", "UXR-4", "UXR-5", "PM-7"}

GAPS = [
    (("D-7 стоит в ранге первой (2,00), хотя её нельзя начать раньше четверга.", "D-7 ranks first (2.00) even though it cannot start before Thursday."),
     ("1 SP делит любой Impact почти без потерь: мелкие задачи всплывают наверх. Высокий ранг значит «дёшево и полезно», а не «делать первой» — в плане D-7 остаётся в четверг после D-3–D-5.",
      "1 SP divides any Impact with almost no loss, so small tasks float up. A high rank means “cheap and useful”, not “do first” — in the plan D-7 stays on Thursday after D-3–D-5.")),
    (("Глубинные интервью UXR-3 получают лишь Medium (1,00).", "The UXR-3 deep interviews get only Medium (1.00)."),
     ("Effort 5 честно отражает объём, но без интервью спринт не даёт ответа. Задачи критического пути помечены в Jira меткой critical-path и не режутся, какой бы ни был ранг.",
      "Effort 5 honestly reflects the volume, but without interviews the sprint gives no answer. Critical-path tasks carry a critical-path label in Jira and are never cut, whatever their rank.")),
    (("Рекрутинг UXR-2 — Low (0,80), но от него зависят все интервью.", "Recruiting UXR-2 is Low (0.80), yet every interview depends on it."),
     ("Низкий ранг — сигнал не отменить задачу, а удешевить её: рекрутить через полевых агентов из PM-4 и списки из PM-2, а не с нуля.",
      "A low rank is a signal not to drop the task but to make it cheaper: recruit through the field agents from PM-4 and the lists from PM-2, not from scratch.")),
]

DECISIONS = [
    (("Оценивала существующий бэклог, а не новый", "Scored the existing backlog, not a new one"),
     ("Перенесла в Jira все 19 задач из прошлого шага с теми же Story Points: так видно, как меняется картина, когда к оценке усилий добавляется ценность.",
      "Moved all 19 tasks from the previous step into Jira with the same Story Points, so you can see how the picture changes when value is added to effort.")),
    (("Привязала Impact к решению спринта", "Tied Impact to the sprint decision"),
     ("«Важность вообще» оценивается по ощущениям. Вопрос «меняет ли результат решение по H1–H3» даёт одинаковую оценку у разных людей.",
      "“General importance” is scored by feel. The question “can the result change the decision on H1–H3” gives the same score from different people.")),
    (("Разделила приоритет и порядок", "Separated priority from order"),
     ("Priority и rank в Jira — по Impact / Effort, порядок выполнения — по критическому пути. Метка critical-path защищает задачи, без которых спринт не даст ответа.",
      "Priority and rank in Jira follow Impact / Effort; execution order follows the critical path. The critical-path label protects tasks the sprint cannot answer without.")),
    (("Использовала ранг для сокращения объёма", "Used the rank to cut scope"),
     ("Главная польза метода в спринте — быстро решить, что убрать при нехватке людей или времени, не споря заново о каждой задаче.",
      "The method’s main use in a sprint is deciding fast what to drop when people or time run short, without re-arguing every task.")),
]

CUT = [("D-6", ("Убираем: демо собираем из артефактов синтеза.", "Drop: the demo is built from the synthesis artefacts.")),
       ("D-4", ("Убираем: H3 проверяем интервью и оценкой осуществимости PM-5, без прототипа.", "Drop: H3 is checked by interviews and the PM-5 feasibility note, no prototype.")),
       ("UXR-2", ("Оставляем — критический путь, но удешевляем через агентов.", "Keep — critical path, but make it cheaper via agents.")),
       ("D-2", ("Убираем: дизайнер смотрит записи интервью вместо живого участия.", "Drop: the designer watches interview recordings instead of joining live.")),
       ("D-1", ("Убираем: аудит флоу переносим в спринт 2.", "Drop: the flow audit moves to sprint 2."))]

ROLE_OF = {"PM": "r1", "UXR": "r2", "D": "r3"}
DAY_ORDER = {"Пн": 0, "Вт": 1, "Ср": 2, "Чт": 3, "Пт": 4}


def prio(r):
    return next(p for t, p in PRIO if r >= t)


def rows():
    out = []
    for n, t in enumerate(TASKS, 1):
        tid, title, hyp, sp, when, dep, story, why_sp, done = t
        imp, why = SCORES[tid]
        assert sp in (1, 2, 3, 5, 8) and 1 <= imp <= 5
        r = round(imp / sp, 2)
        out.append(dict(key=f"JABU-{n}", id=tid, title=title, hyp=hyp, sp=sp, when=when, dep=dep, story=story, done=done,
                        imp=imp, why=why, r=r, prio=prio(r), crit=tid in CRIT, day=DAY_ORDER[when[:2]], role=tid.split("-")[0]))
    assert len(out) == 19 and sum(x["sp"] for x in out) == 62
    out.sort(key=lambda x: (-x["r"], -x["imp"], x["sp"]))
    for k, x in enumerate(out, 1):
        x["rank"] = k
    return out


def fmt(v, i):
    s = f"{v:.2f}"
    return s.replace(".", ",") if i == 0 else s


def _tid(t):
    return f'<span class="tid {ROLE_OF[t.split("-")[0]]}">{t}</span>'


def _day(w, i):
    if i == 0:
        return w
    for ru, en in DAYS.items():
        w = w.replace(ru, en)
    return w


def build(i):
    R = rows()
    o = {}
    o["k3_v"] = str(sum(1 for x in R if x["prio"] == "Highest"))
    cut = [x for x in R if x["id"] in {c for c, _ in CUT} and x["id"] not in CRIT]
    o["k4_v"] = f"{sum(x['sp'] for x in cut)} SP"
    o["impact_scale"] = "".join(f'<tr><td class="num"><span class="imp i{v}">{v}</span></td><td><b>{e(m[i])}</b></td><td>{e(q[i])}</td></tr>' for v, m, q in IMPACT)
    o["prio_scale"] = "".join(f'<tr><td class="num">{PRIO_RANGE[p][i]}</td><td><span class="pr" data-p="{p}"></span> {p}</td>'
                              f'<td class="num">{sum(1 for x in R if x["prio"] == p)}</td></tr>' for _, p in PRIO)

    o["matrix"] = "".join(
        f'<tr><td class="num">{x["rank"]}</td><td>{_tid(x["id"])} <b>{e(x["title"][i])}</b><br><span class="jsx">{e(x["story"][i])}</span></td>'
        f'<td class="num"><span class="imp i{x["imp"]}">{x["imp"]}</span></td><td class="num"><span class="sp">{x["sp"]}</span></td>'
        f'<td class="num"><b>{fmt(x["r"], i)}</b></td><td><span class="pr" data-p="{x["prio"]}"></span> {x["prio"]}</td>'
        f'<td class="why">{e(x["why"][i])}</td></tr>' for x in R)

    # 5 x 5 map: rows Impact 5..1, columns Effort 1,2,3,5,8
    cells = []
    for imp in (5, 4, 3, 2, 1):
        cells.append(f'<div class="ax-y num">{imp}</div>')
        for sp in (1, 2, 3, 5, 8):
            zone = ("qw" if sp <= 3 else "bb") if imp >= 4 else ("fi" if sp <= 3 else "mp")
            chips = "".join(f'<span class="tid {ROLE_OF[x["role"]]}" title="{e(x["title"][i])}">{x["id"]}</span>'
                            for x in R if x["imp"] == imp and x["sp"] == sp)
            cells.append(f'<div class="cell z-{zone}">{chips}</div>')
    cells.append('<div></div>' + "".join(f'<div class="ax-x num">{sp}</div>' for sp in (1, 2, 3, 5, 8)))
    o["map"] = "".join(cells)

    o["gaps"] = "".join(f'<li><span class="n">{k}</span><div><b>{e(h[i])}</b>{e(p[i])}</div></li>' for k, (h, p) in enumerate(GAPS, 1))
    by = {x["id"]: x for x in R}
    o["cut"] = "".join(f'<tr><td>{_tid(c)} {e(by[c]["title"][i])}</td><td class="num">{fmt(by[c]["r"], i)}</td>'
                       f'<td class="num"><span class="sp">{by[c]["sp"]}</span></td><td>{e(d[i])}</td></tr>' for c, d in CUT)
    o["decisions"] = "".join(f'<li><span class="n">{k}</span><div><b>{e(h[i])}</b>{e(p[i])}</div></li>' for k, (h, p) in enumerate(DECISIONS, 1))

    data = [dict(k=x["key"], id=x["id"], t=x["title"][i], h=x["hyp"], sp=x["sp"], imp=x["imp"], r=fmt(x["r"], i), rv=x["r"],
                 p=x["prio"], rank=x["rank"], day=x["day"], when=_day(x["when"], i), dep=x["dep"], s=x["story"][i], d=x["done"][i],
                 w=x["why"][i], c=x["crit"], role=x["role"]) for x in R]
    labels = {"story": ("Job Story", "Job Story")[i], "done": ("Готово, когда", "Done when")[i], "why": ("Почему такой Impact", "Why this Impact")[i],
              "sp": "Story Points", "imp": "Impact", "ratio": "Impact / Effort", "prio": ("Приоритет", "Priority")[i],
              "epic": ("Эпик", "Epic")[i], "dep": ("Зависимости", "Dependencies")[i], "when": ("Когда", "When")[i],
              "assignee": ("Исполнитель", "Assignee")[i], "status": ("Статус", "Status")[i], "todo": ("К выполнению", "To Do")[i],
              "labels": ("Метки", "Labels")[i], "rank": ("Ранг", "Rank")[i], "details": ("Подробности", "Details")[i],
              "roles": {"PM": ("Продакт", "PM")[i], "UXR": ("UX-исследователь", "UX researcher")[i], "D": ("Дизайнер", "Designer")[i]}}
    o["data"] = json.dumps({"rows": data, "L": labels}, ensure_ascii=False).replace("</", "<\\/")
    return o


def write_csv(path):
    """CSV for Jira's CSV importer: map Story Points, Priority, Labels; Impact goes to a custom number field."""
    import csv
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Summary", "Issue Type", "Description", "Story Points", "Impact", "Impact/Effort", "Priority", "Rank", "Epic", "Labels", "Labels"])
        for x in rows():
            w.writerow([f'{x["id"]} · {x["title"][0]}', "Task",
                        f'Job Story: {x["story"][0]}\nГотово, когда: {x["done"][0]}\nПочему Impact {x["imp"]}: {x["why"][0]}\nЗависимости: {x["dep"]}',
                        x["sp"], x["imp"], fmt(x["r"], 1), x["prio"], x["rank"], x["hyp"], "discovery", "critical-path" if x["crit"] else ""])
