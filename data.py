class Messages:
    NOT_ENOUGH_DATA_FOR_CREATE = 'Недостаточно данных для создания учетной записи'
    LOGIN_ALREADY_EXISTS = 'Этот логин уже используется. Попробуйте другой.'
    NOT_ENOUGH_DATA_FOR_LOGIN = 'Недостаточно данных для входа'
    ACCOUNT_NOT_FOUND = 'Учетная запись не найдена'
    COURIER_NOT_FOUND = 'Курьера с таким id нет.'
    NOT_ENOUGH_DATA_FOR_SEARCH = 'Недостаточно данных для поиска'
    COURIER_ID_NOT_FOUND = 'Курьера с таким id не существует'
    ORDER_NOT_FOUND = 'Заказа с таким id не существует'
    ORDER_BY_TRACK_NOT_FOUND = 'Заказ не найден'


class OrderData:
    DEFAULT_ORDER = {
        'firstName': 'Naruto',
        'lastName': 'Uchiha',
        'address': 'Konoha, 142 apt.',
        'metroStation': 4,
        'phone': '+7 800 355 35 35',
        'rentTime': 5,
        'deliveryDate': '2026-06-06',
        'comment': 'Saske, come back to Konoha'
    }
