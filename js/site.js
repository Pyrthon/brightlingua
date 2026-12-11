/* BrightLingua — свой скрипт сайта (л/р №5) */

// цены за одно занятие по разделам таблицы из л/р №4 (дети / школьники / взрослые)
var PRICES = {
    english: [500, 550, 650],
    spanish: [700, 760, 820],
    italian: [650, 720, 800],
    japanese: [600, 700, 780],
    chinese: [600, 700, 780]
};

// возраст ученика -> раздел таблицы цен
function getTariff(age) {
    if (age < 13) {
        return { index: 0, name: 'Дети 7–12 лет' };
    }
    if (age < 18) {
        return { index: 1, name: 'Школьники 13–17 лет' };
    }
    return { index: 2, name: 'Взрослые' };
}

// проверка данных формы, возвращает описание первой ошибки или null
function validateOrder(field) {
    var name = field.name.trim();
    var phone = field.phone.trim();
    var age = Number(field.age);
    var lessons = Number(field.lessons);

    if (name.length < 2) {
        return 'Введите имя и фамилию (не меньше 2 символов).';
    }
    if (phone.length === 0) {
        return 'Укажите номер телефона.';
    }
    if (!/^\+?[0-9]{7,15}$/.test(phone.replace(/[\s()\-]/g, ''))) {
        return 'Телефон должен содержать от 7 до 15 цифр, например +7 (900) 000-00-00.';
    }
    if (!PRICES[field.language]) {
        return 'Выберите язык обучения.';
    }
    if (field.age === '' || isNaN(age) || age < 7) {
        return 'Возраст ученика должен быть целым числом начиная с 7 лет.';
    }
    if (isNaN(lessons) || lessons < 8 || lessons > 15) {
        return 'Количество занятий должно быть от 8 до 15.';
    }
    return null;
}

var form = document.forms['enrollForm'];

form.addEventListener('submit', function (event) {
    // иначе браузер перезагрузит страницу
    event.preventDefault();

    var field = form.elements;
    var order = {
        name: field.name.value.trim(),
        phone: field.phone.value.trim(),
        email: field.email.value.trim(),
        language: field.language.value,
        age: field.age.value,
        lessons: field.lessons.value,
        message: field.message.value.trim()
    };

    var error = validateOrder(order);
    if (error) {
        Swal.fire({
            icon: 'error',
            title: 'Проверьте данные',
            text: error
        });
        return;
    }

    var data = new FormData(form);
    var tariff = getTariff(Number(order.age));
    var price = PRICES[order.language][tariff.index];
    var total = price * Number(order.lessons);

    order.tariff = tariff.name;
    order.pricePerLesson = price;
    order.total = total;
    order.formData = Array.from(data.entries());
    console.log(order);

    Swal.fire({
        icon: 'success',
        title: 'Заказ оформлен',
        html: 'Здравствуйте, ' + order.name + '!<br>' +
            'Группа: ' + tariff.name + '<br>' +
            'Занятий: ' + order.lessons + ' × ' + price + ' ₽<br>' +
            'Итого: <b>' + total + ' ₽</b><br>' +
            'Мы позвоним на номер ' + order.phone + '.'
    });

    form.reset();
});
