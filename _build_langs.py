# -*- coding: utf-8 -*-
"""Генерирует страницы языков для сайта BrightLingua (л/р №2)."""
import io, os

NAV = """<nav class="navbar navbar-expand-lg navbar-dark bg-dark">
    <div class="container">
        <a class="navbar-brand" href="index.html">BrightLingua</a>
        <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#mainNav">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="mainNav">
            <ul class="navbar-nav mr-auto">
                <li class="nav-item"><a class="nav-link" href="index.html">Главная</a></li>
                <li class="nav-item active"><a class="nav-link" href="courses.html">Языки</a></li>
                <li class="nav-item"><a class="nav-link" href="prices.html">Цены</a></li>
                <li class="nav-item"><a class="nav-link" href="contacts.html">Контакты</a></li>
            </ul>
            <a class="btn btn-warning" href="contacts.html">Записаться на занятие</a>
        </div>
    </div>
</nav>"""

FOOTER = """<footer class="bg-dark text-white py-4">
    <div class="container">
        <div class="row">
            <div class="col-md-6">
                <p class="mb-1">BrightLingua — школа иностранных языков</p>
                <p class="mb-0">г. Ульяновск, ул. Гончарова, 21 · +7 (8422) 000-00-00</p>
            </div>
            <div class="col-md-6 text-md-right">
                <a class="text-white d-block mb-1" href="courses.html">Наши языки</a>
                <a class="text-white d-block" href="contacts.html">Обратная связь</a>
            </div>
        </div>
    </div>
</footer>"""

PAGE = u"""<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title} — BrightLingua</title>
    <link rel="icon" type="image/png" href="favicon.png">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.5.3/dist/css/bootstrap.min.css">
    <link rel="stylesheet" href="styles.css">
</head>
<body>

{nav}

<div class="container my-4">
    <nav aria-label="breadcrumb">
        <ol class="breadcrumb">
            <li class="breadcrumb-item"><a href="index.html">Главная</a></li>
            <li class="breadcrumb-item"><a href="courses.html">Языки</a></li>
            <li class="breadcrumb-item active" aria-current="page">{crumb}</li>
        </ol>
    </nav>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
</div>

<div class="container mb-5">
    <div class="row">
        <div class="col-lg-7">
            <img src="{image}" class="img-fluid rounded mb-4" alt="{alt}">

            <h3>Чему вы научитесь</h3>
            <ul>
{goals}
            </ul>

            <h3 class="mt-4">Как проходят занятия</h3>
            <p>{how}</p>

            <h3 class="mt-4">Расписание групп</h3>
            <div class="table-responsive">
                <table class="table table-striped table-bordered">
                    <thead class="thead-dark">
                        <tr>
                            <th scope="col">Группа</th>
                            <th scope="col">Дни</th>
                            <th scope="col">Время</th>
                            <th scope="col">Стоимость занятия</th>
                        </tr>
                    </thead>
                    <tbody>
{schedule}
                    </tbody>
                </table>
            </div>
        </div>

        <div class="col-lg-5">
            <div class="card mb-4">
                <div class="card-header">
                    Курс в цифрах
                </div>
                <ul class="list-group list-group-flush">
{numbers}
                </ul>
            </div>
            <div class="card mb-4">
                <div class="card-body">
                    <h5 class="card-title">Пример расчёта стоимости курса</h5>
                    <p class="card-text mb-0">Девочке 11 лет подходит группа «Дети 7–12 лет»: одно занятие английского языка стоит 500 ₽. За курс из 10 занятий нужно заплатить 500 ₽ × 10 = 5 000 ₽.</p>
                </div>
            </div>
            <div class="alert alert-warning" role="alert">
                <h5 class="alert-heading">Пробное занятие</h5>
                <p class="mb-0">Первое занятие бесплатное. Запишитесь через форму на странице контактов.</p>
            </div>
            <a class="btn btn-primary btn-lg btn-block" href="contacts.html" role="button">Записаться на курс</a>
        </div>
    </div>
</div>

{footer}

</body>
</html>
"""

LANGS = [
    dict(
        file=u"english.html", crumb=u"Английский язык", title=u"Английский язык",
        lead=u"Общий английский для детей, школьников и взрослых, подготовка к экзаменам и разговорные клубы.",
        image=u"img/english-hands.jpg", alt=u"Занятие по английскому языку",
        goals=[
            u"понимать речь на слух и свободно говорить на бытовые темы;",
            u"уверенно писать письма, эссе и сообщения;",
            u"подготовиться к школьным экзаменам и международным тестам;",
            u"расширить словарный запас до 3 000 слов за учебный год.",
        ],
        how=u"Занятия проходят в группах до 8 человек. Половину времени мы говорим по-английски: обсуждаем фильмы, новости и планы на отпуск. Домашние задания проверяет преподаватель индивидуально.",
        schedule=[
            (u"Дети 7–12 лет", u"пн, ср, пт", u"16:00–17:00", u"500 ₽"),
            (u"Школьники 13–17 лет", u"вт, чт", u"17:30–19:00", u"550 ₽"),
            (u"Взрослые, уровень Beginner", u"пн, ср", u"19:00–20:30", u"650 ₽"),
        ],
        numbers=[
            (u"Занятий в курсе", u"8–15"),
            (u"Длительность занятия", u"60 минут"),
            (u"Размер группы", u"до 8 человек"),
        ],
        free=70,
    ),
    dict(
        file=u"spanish.html", crumb=u"Испанский язык", title=u"Испанский язык",
        lead=u"¿Hablas español? Кастильский испанский с носителем языка: разговорная практика с первых занятий.",
        image=u"img/spanish-chalkboard.jpg", alt=u"Школьная доска с надписью ¿Hablas español?",
        goals=[
            u"правильно произносить звуки и ставить ударения;",
            u"поддерживать разговор в кафе, отеле и аэропорту;",
            u"понимать речь носителей языка на слух;",
            u"читать несложные тексты и смотреть фильмы в оригинале.",
        ],
        how=u"Курс ведёт преподаватель из Валенсии. Мы много говорим вслух, разыгрываем диалоги и слушаем песни на испанском. Грамматика разбирается на практических примерах.",
        schedule=[
            (u"Дети 7–12 лет", u"ср, сб", u"15:00–16:00", u"700 ₽"),
            (u"Школьники 13–17 лет", u"пн, чт", u"16:30–18:00", u"760 ₽"),
            (u"Взрослые, разговорный клуб", u"сб", u"12:00–14:00", u"820 ₽"),
        ],
        numbers=[
            (u"Занятий в курсе", u"8–15"),
            (u"Длительность занятия", u"60–120 минут"),
            (u"Язык общения на занятии", u"испанский"),
        ],
        free=45,
    ),
    dict(
        file=u"italian.html", crumb=u"Итальянский язык", title=u"Итальянский язык",
        lead=u"Parli italiano? Курс для туристов и для тех, кто собирается учиться в итальянских университетах.",
        image=u"img/italian-teacher.jpg", alt=u"Преподаватель итальянского языка с учебниками",
        goals=[
            u"заказывать еду в ресторане и объясняться в магазине;",
            u"рассказывать о себе, семье и работе;",
            u"пользоваться общественным транспортом и бронировать жильё;",
            u"понимать жесты, без которых итальянцы не обходятся.",
        ],
        how=u"Интенсив на два месяца. Каждое занятие построено вокруг одной ситуации: поездка, ужин, знакомство, экскурсия. Домашние задания короткие, но с обязательной проверкой.",
        schedule=[
            (u"Дети 7–12 лет", u"вт, пт", u"15:30–16:30", u"650 ₽"),
            (u"Школьники 13–17 лет", u"ср, сб", u"17:00–18:30", u"720 ₽"),
            (u"Взрослые, курс для туристов", u"вт, чт", u"19:00–20:30", u"800 ₽"),
        ],
        numbers=[
            (u"Занятий в курсе", u"8–15"),
            (u"Длительность занятия", u"60–90 минут"),
            (u"Размер группы", u"до 8 человек"),
        ],
        free=55,
    ),
    dict(
        file=u"japanese.html", crumb=u"Японский язык", title=u"Японский язык",
        lead=u"Хирагана, катакана, первые иероглифы и подготовка к уровням JLPT N5–N3.",
        image=u"img/japanese-class.jpg", alt=u"Студенты на занятии по японскому языку",
        goals=[
            u"читать и писать хираганой и катаканой;",
            u"знать около 300 иероглифов за первый год обучения;",
            u"представляться, делать заказ и спрашивать дорогу;",
            u"понимать простые диалоги и объявления.",
        ],
        how=u"Каждое занятие начинается с иероглифической разминки, затем идёт разговорная практика в парах. К курсу прилагаются прописи, чтобы правильно ставить черты.",
        schedule=[
            (u"Дети 10–12 лет", u"ср, сб", u"14:00–15:00", u"600 ₽"),
            (u"Школьники 13–17 лет", u"пн, пт", u"16:00–17:30", u"700 ₽"),
            (u"Взрослые, подготовка к JLPT N5", u"вс", u"11:00–13:00", u"780 ₽"),
        ],
        numbers=[
            (u"Занятий в курсе", u"8–15"),
            (u"Длительность занятия", u"60–120 минут"),
            (u"Иероглифов за первый год", u"около 300"),
        ],
        free=35,
    ),
    dict(
        file=u"chinese.html", crumb=u"Китайский язык", title=u"Китайский язык",
        lead=u"Путунхуа, пиньинь и базовые иероглифы, подготовка к экзамену HSK.",
        image=u"img/chinese-pinyin.jpg", alt=u"Китайские иероглифы и пиньинь на доске",
        goals=[
            u"правильно произносить четыре тона;",
            u"читать и писать пиньинем;",
            u"запоминать иероглифы по ключам и радикалам;",
            u"поддерживать простой разговор и вести переписку.",
        ],
        how=u"Мы учимся слышать тоны, поэтому много слушаем и повторяем вслух. Иероглифы разбираем по составным частям — так их проще запомнить. Занятия ведёт преподаватель, год проживший в Харбине.",
        schedule=[
            (u"Дети 10–12 лет", u"пн, чт", u"15:00–16:00", u"600 ₽"),
            (u"Школьники 13–17 лет", u"ср, сб", u"16:30–18:00", u"700 ₽"),
            (u"Взрослые, подготовка к HSK 1–2", u"вс", u"13:00–15:00", u"780 ₽"),
        ],
        numbers=[
            (u"Занятий в курсе", u"8–15"),
            (u"Длительность занятия", u"60–120 минут"),
            (u"Размер группы", u"до 8 человек"),
        ],
        free=60,
    ),
]

os.chdir(os.path.dirname(os.path.abspath(__file__)))

for lang in LANGS:
    goals = u"\n".join(u"                <li>%s</li>" % g for g in lang["goals"])
    schedule = u"\n".join(
        u"                        <tr>\n"
        u"                            <th scope=\"row\">%s</th>\n"
        u"                            <td>%s</td>\n"
        u"                            <td>%s</td>\n"
        u"                            <td>%s</td>\n"
        u"                        </tr>" % row
        for row in lang["schedule"]
    )
    numbers = u"\n".join(
        u"                    <li class=\"list-group-item d-flex justify-content-between align-items-center\">%s"
        u"<span class=\"badge badge-primary badge-pill\">%s</span></li>" % pair
        for pair in lang["numbers"]
    )
    html = PAGE.format(
        title=lang["title"], crumb=lang["crumb"], lead=lang["lead"],
        image=lang["image"], alt=lang["alt"], goals=goals, how=lang["how"],
        schedule=schedule, numbers=numbers,
        nav=NAV, footer=FOOTER,
    )
    with io.open(lang["file"], "w", encoding="utf-8", newline="\r\n") as f:
        f.write(html)
    print(lang["file"], "ok")
