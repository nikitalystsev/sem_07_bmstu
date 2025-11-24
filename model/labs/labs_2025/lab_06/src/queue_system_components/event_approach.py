
from queue_system_components.event import Event, EventTypes
from queue_system_components.voice_robot_assistant import VoiceRobotAssistant
from queue_system_components.client import Client
from queue_system_components.my_operator import Operator
from queue_system_components.buffer_memory import BufferMemory
from queue_system_components.impatient_generator import ImpatientGenerator


class SBS:
    """
    Класс, реализующий список будущих событий
    """

    def __init__(self) -> None:
        """
        Инициализация атрибутов класса
        """

        self._sbs: list[Event] = list()  # собственно список будущих событий

    def add_event(self, event: Event):
        """
        Метод позволяет добавить событие в список будущих событий
        """
        self._sbs.append(event)
        self._sbs.sort(key=lambda e: e.get_time())

    def get_event(self):
        """
        Вытаскивает событие с минимальным временем из списка будущих событий
        """

        return self._sbs.pop(0)

    def clean(self):
        """
        Метод очищает список будущих событий
        """
        self._sbs.clear()

    def length(self):
        """
        Мето возвращает длину списка будущих событий
        """

        return len(self._sbs)


class EventApproach:
    """
    Класс, реализующий событийный принцип протяжки модельного времени
    """

    def __init__(
        self,
        client: Client,
        voice_robot_assistant: VoiceRobotAssistant,
        buffer_memory: BufferMemory,
        operators: list[Operator],
        impatient_generator: ImpatientGenerator,
        count_tasks: int
    ) -> None:
        """
        Инициализация атрибутов класса
        """
        self._client = client
        self._voice_robot_assistant = voice_robot_assistant
        self._buffer_memory = buffer_memory
        self._operators = operators
        self._impatient_generator = impatient_generator

        self._count_tasks = count_tasks

        self._sbs: SBS = SBS()  # список будущих событий

        self._event_types = EventTypes(
            cnt_clients=1, cnt_operators=len(self._operators)
        )

    def __prepare(self):
        """
        Подготовительные операции перед началом моделирования
        """
        self._sbs.clean()  # очищаем список будущих событий

        # все операторы свободны (моделирование еще не началось)
        for i in range(len(self._operators)):
            self._operators[i].set_state("free")

        start_generator_event = Event(  # событие --- момент появления первой заявки (сообщения) от генератора (t11)
            self._client.gen_next_client_time(), self._event_types.client(0)
        )
        self._sbs.add_event(start_generator_event)

    def run(self):
        """
        Метод реализующий событийный принцип
        """

        self.__prepare()

        count_tasks_processed = 0

        count_tasks_processed_by_robot = 0

        count_tasks_processed_by_operator_from_buffer = 0

        count_tasks_processed_by_operator_immediately = 0

        count_tasks_impatient = 0

        total_count_tasks = 0

        ind = 0
        while total_count_tasks < self._count_tasks:

            if ind < 10:
                print(f"ind = {ind}")
                print("[+] loop...")

            curr_event = self._sbs.get_event()

            # print(
            #     f"curr_event.get_type() = {curr_event.get_type()}, длина СБС = {self._sbs.length()}"
            # )

            if curr_event.get_type() == self._event_types.client(0):
                total_count_tasks += 1
                if self._voice_robot_assistant.is_served():
                    # print(f"hello, bitch, {cnt_free}")
                    # cnt_free += 1
                    count_tasks_processed += 1
                    count_tasks_processed_by_robot += 1
                else:
                    for i in range(len(self._operators)):
                        if self._operators[i].is_free():
                            print("here")
                            self._operators[i].set_state("busy")
                            operator_time = self._operators[i].get_operator_task_time(
                            )
                            # print(f"operator_time = {operator_time}")
                            next_operator_event = Event(
                                curr_event.get_time() +
                                operator_time,
                                self._event_types.operator(i)
                            )
                            self._sbs.add_event(next_operator_event)

                            count_tasks_processed_by_operator_immediately += 1
                            break
                    else:
                        #     print("add_impatient_time")
                        curr_event.set_imptient_time(
                            self._impatient_generator.get_impatient_time()
                        )
                        self._buffer_memory.write_request(curr_event)

                next_client_event = Event(
                    curr_event.get_time() + self._client.gen_next_client_time(), self._event_types.client(0)
                )
                self._sbs.add_event(next_client_event)

            for i in range(len(self._operators)):
                if curr_event.get_type() == self._event_types.operator(i):  # оператор i обслужил заявку
                    # это значит, что он теперь свободен
                    # print(
                    #     f"operator 1 state = {"free" if self._operators[i].is_free() else "busy"}"
                    # )
                    self._operators[i].set_state("free")

                    count_tasks_processed += 1

            count_task_removed = self._buffer_memory.update_buffer_memory(
                curr_model_time=curr_event.get_time()
            )
            count_tasks_impatient += count_task_removed

            for i in range(len(self._operators)):
                if self._operators[i].is_free():  # если оператор i свободен
                    # пытаемся считать ранее положенную заявку из буферной памяти
                    is_empty, _ = self._buffer_memory.read_request()

                    if not is_empty:  # если буферная память пуста --- положить в оператор i нечего
                        next_event = Event(
                            # продвигаем модельное время
                            curr_event.get_time(
                            ) + self._operators[i].get_operator_task_time(), self._event_types.operator(i)
                        )
                        # кладем заявку из буферной памяти в компьютер 1
                        self._sbs.add_event(next_event)
                        # компьютер 1 обрабатывает заявку
                        self._operators[i].set_state("busy")

                        count_tasks_processed_by_operator_from_buffer += 1

            ind += 1
            
        count_tasks_processed += count_tasks_processed_by_operator_immediately
        
        return total_count_tasks, count_tasks_processed, count_tasks_processed_by_robot, count_tasks_processed_by_operator_from_buffer, count_tasks_processed_by_operator_immediately, count_tasks_impatient, self._buffer_memory.length(), count_tasks_impatient / (count_tasks_impatient + count_tasks_processed)
