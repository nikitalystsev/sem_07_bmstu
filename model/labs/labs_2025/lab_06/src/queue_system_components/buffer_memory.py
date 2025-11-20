from queue_system_components.event import Event


class BufferMemory:
    """
    Класс, реализующий компонент буферной памяти СМО (она же очередь, она же накопитель)
    Cудя по условию лабы, тут объемы очередей/накопителей/буферной памяти бесконечные
    """

    def __init__(self):
        """
        Инициализация атрибутов класса
        """
        self._p: list[Event] = list()  # одномерный массив

        self._cur_len = 0

    def write_request(self, event: Event):
        """
        Метод для вставки данных в буферную память.
        x --- какие то данные
        """
        self._p.append(event)

        self._cur_len += 1

    def read_request(self) -> tuple[bool, Event]:
        """
        Метод для чтения данных из буферной памяти
        """
        if not self.is_empty():
            self._cur_len -= 1
            return False, self._p.pop(0)

        return True, Event(0, "")  # пустое событие

    def is_empty(self) -> bool:
        """
        Нет ли сообщений в буферной памяти?
        """

        return self._cur_len == 0

    def update_buffer_memory(self, curr_model_time):
        """
        Метод для обновления буферной памяти
        """
        removed = 0
        new_q = []

        for event in self._p:
            impatient_time = event.get_imptient_time()
            if not impatient_time:
                raise ValueError("No impatient time! WTF!!!")
            if event.get_time() + impatient_time < curr_model_time:
                removed += 1   # этот клиент стал нетерпеливым
            else:
                new_q.append(event)  # оставляем в буфере

        self._p = new_q
        self._cur_len = len(self._p)

        return removed

    def length(self):
        """
        Метод возвращает текущую длину буфера
        """

        return len(self._p)
