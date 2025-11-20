from queue_system_components.distributions import UniformDistribution, ErlangDistribution, PoissonDistribution, ExponentialDistribution, NormalDistribution


class ImpatientGenerator:
    """
    Класс реализющий кгенератор терпения
    """

    def __init__(
        self,
        disctribution: UniformDistribution | ErlangDistribution | PoissonDistribution | ExponentialDistribution | NormalDistribution
    ) -> None:
        """
        Инициализация атрибутов класса
        Если компьютер обрабатывает запрос за 30 минут, то t = 30
        """
        self._distribution = disctribution

        self._is_free = True

    def get_impatient_time(self):
        """
        Метод возвращает момент времени t_i
        """

        return self._distribution.Ti()

    def set_state(self, state: str):
        """
        Установка состояния ОА
        """
        # print(f"computer.set_state() is called, state that is gonna set = {state}")

        if state == "free":
            self._is_free = True
        else:
            self._is_free = False

    def is_free(self) -> bool:
        """
        Возвращает состояние ОА
        """
        return self._is_free
