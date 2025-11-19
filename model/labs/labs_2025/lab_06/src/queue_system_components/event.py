#
class EventTypes:

    def __init__(self, cnt_clients, cnt_operators) -> None:
        """
        Инициализация атрибутов класса
        """
        self._client_labels = [f"client_{i + 1}" for i in range(cnt_clients)]
        self._operator_labels = [
            f"operator_{i + 1}" for i in range(cnt_operators)
        ]

    def client(self, ind: int):
        return self._client_labels[ind]

    def operator(self, ind: int):
        return self._operator_labels[ind]


class Event:
    """
    Класс, представляющий собой событие в СМО
    """

    def __init__(self, time: float, _type: str):
        """
        Инициализация атрибутов класса
        """
        self._time = time
        self._type = _type

        self._impatient_time = None

    def get_time(self):
        """
        Метод возвращает время наступления события
        """
        return self._time

    def get_type(self):
        """
        Метод возвращает тип события (от клиента, оператора или от компьютера)
        """
        return self._type

    def set_imptient_time(self, impatient_time: int | float):
        """
        Метод устанавливает время нетерпения для звонка, попавшего в очередь
        """
        self._impatient_time = impatient_time

    def get_imptient_time(self):
        """
        Метод возвращает нетерпения для звонка, попавшего в очередь
        """

        return self._impatient_time
