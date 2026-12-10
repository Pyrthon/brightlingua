# -*- coding: utf-8 -*-
"""Использует в разметке все селекторы из примера styles.css (л/р №3)."""
import io

def patch(path, pairs):
    with io.open(path, encoding="utf-8", newline="") as f:
        html = f.read()
    for old, new in pairs:
        assert html.count(old) == 1, (path, old)
        html = html.replace(old, new)
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(html)
    print(path, "ok")

# --- цены: цена занятия в примере расчёта и строка в таблице ---
patch("prices.html", [
    (u'''                    <p class="card-text">Пример: девочка 11 лет обучается английскому языку в группе для детей, количество занятий — 10. Одно занятие стоит 500 ₽. Стоимость курса: 500 ₽ × 10 = 5 000 ₽.</p>
                    <p class="card-text mb-0">Пример для школьника 14 лет на курсе испанского языка (группа 13–17 лет): 760 ₽ × 10 = 7 600 ₽.</p>''',
     u'''                    <p class="card-text">Пример: девочка 11 лет обучается английскому языку в группе для детей, количество занятий — 10. Одно занятие стоит <strong class="price schedule">500 ₽</strong>Стоимость курса: <strong class="price">500 ₽ × 10 = 5 000 ₽</strong></p>
                    <p class="card-text mb-0">Пример для школьника 14 лет на курсе испанского языка (группа 13–17 лет): 760 ₽ × 10 = 7 600 ₽.</p>'''),
    (u'''                        <th scope="row">Взрослые</th>
                        <td>650 ₽</td>''',
     u'''                        <th scope="row" class="schedule">Взрослые</th>
                        <td class="price schedule">650 ₽</td>'''),
])

# --- контакты: заголовок формы и итоговая стоимость ---
patch("contacts.html", [
    (u'''                <div class="card-header">
                    Заявка на обучение
                </div>''',
     u'''                <div class="card-header price schedule">
                    <strong>Оформление заказа</strong>
                    Итоговая стоимость рассчитывается по тарифам страницы «Цены».
                </div>'''),
])
