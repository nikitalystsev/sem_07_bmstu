import random


class VoiceRobotAssistant:
    """
    Класс реализющий голосового робота помощника
    """

    def __init__(
        self,
        P: float  # вероятность того, что голосовой робот помощник сможет полностью обслужить клиента
    ) -> None:
        """
        Инициализация атрибутов класса
        """
        self._P = P

    def is_served(self):
        """
        Метод, проверяющий, смог ли голосовой робот помощник полностью обслужить клиента
        """
        prob = random.random()

        # print(f"self._P = {self._P}, prob = {prob}")

        return prob < self._P
