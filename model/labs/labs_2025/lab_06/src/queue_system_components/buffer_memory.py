from event import Event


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
# class BufferMemory:
#     """
#     Класс, реализующий компонент буферной памяти СМО (она же очередь, она же накопитель)
#     """

#     def __init__(self):
#         """
#         Инициализация атрибутов класса
#         """
#         self._lm = 10
#         self._p: list = [0 for _ in range(self._lm)]

#         self._np = 0  # число сообщений в памяти
#         self._poln = False  # признак переполнения памяти
#         self._pust = False  # признак отсутствия сообщений
#         # номер последнего сообщения, поступившего в память (так как индексы с 0)
#         self._npos = -1
#         self._nper = -1

#     def insert_request(self, x: int | float) -> bool:
#         """
#         Метод для вставки данных в буферную память.
#         x --- какие то данные, я думаю в этой лабе это будет время генерации события
#         """
#         if self._np == self._lm:  # если буфферная память полная
#             self._poln = True
#         else:
#             self._poln = False
#             self._np += 1
#             self._npos += 1
#             self._p[self._npos] = x

#             if self._npos != self._lm - 1:  # так как индексы с 0
#                 pass
#             else:
#                 self._npos = -1

#         if self._poln:
#             return self._poln

#         return False

#     def read_request(self):
#         """
#         Метод для чтения данных из буферной памяти
#         """
#         x: float = 0
#         if self._np == 0:
#             self._pust = True
#         else:
#             self._pust = False
#             self._np -= 1
#             self._nper += 1
#             x = self._p[self._nper]

#             if self._nper != self._lm - 1:  # так как индексы с 0
#                 pass
#             else:
#                 self._nper = -1

#         if self._pust:
#             return self._pust, x

#         return False, x
