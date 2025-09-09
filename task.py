import datetime


class OnlineSalesRegisterCollector:
    def __init__(self):
        self.__name_items = []
        self.__item_price = {
            'чипсы': 50,
            'кола': 100,
            'печенье': 45,
            'молоко': 55,
            'кефир': 70
        }
        self.__tax_rate = {
            'чипсы': 20,
            'кола': 20,
            'печенье': 20,
            'молоко': 10,
            'кефир': 10
        }

    # 1. Напиши геттеры
    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return len(self.__name_items)

    # 2. Добавь товар в чек
    def add_item_to_cheque(self, name):
        if not (0 < len(name) <= 40):
            raise ValueError('Название должно содержать от 1 до 40 символов')
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        self.__name_items.append(name)

    # 3. Удали товар из чека

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        self.__name_items.remove(name)

    # Скидка
    def apply_discount(self, total):
        return total * 0.9 if self.number_items > 10 else total

    # 4,5,6 Подсчёт суммы и налогов
    def check_amount(self):
        total = sum(self.__item_price[item] for item in self.__name_items)
        return self.apply_discount(total)

    def tax_calculation(self, rate):
        items = [item for item in self.__name_items if self.__tax_rate[item] == rate]
        total = sum(self.__item_price[item] for item in items)
        total = self.apply_discount(total)
        return total * (rate / 100)

    def twenty_percent_tax_calculation(self):
        return self.tax_calculation(20)

    def ten_percent_tax_calculation(self):
        return self.tax_calculation(10)

    def total_tax(self):
        return self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()

    # 8. Верни номер телефона покупателя
    @staticmethod
    def get_telephone_number(telephone_number):
        if not isinstance(telephone_number, (int, str)):
            raise ValueError('Необходимо ввести цифры')

        telephone_str = str(telephone_number).strip()

        if telephone_str.startswith("+7"):
            telephone_str = telephone_str[2:]
        elif telephone_str.startswith("8"):
            telephone_str = telephone_str[1:]
        elif telephone_str.startswith("7"):
            telephone_str = telephone_str[1:]

        if not telephone_str.isdigit():
            raise ValueError('Необходимо ввести только цифры')

        if len(telephone_str) != 10:
            raise ValueError('Номер должен содержать 10 цифр')

        return f"+7{telephone_str}"

    # Дополнительное задание
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()

        date = [
            ['часы', lambda x: x.hour],
            ['минуты', lambda x: x.minute],
            ['день', lambda x: x.day],
            ['месяц', lambda x: x.month],
            ['год', lambda x: x.year],
        ]

        for name, func in date:
            date_and_time.append(f"{name}: {func(now)}")

        return date_and_time



