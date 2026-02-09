import abc

from dto import Point, Velocity


class ICommand(abc.ABC):
    @abc.abstractmethod
    def execute(self) -> None:
        """Выполняет какое-то действие."""


class IResolver(abc.ABC):
    @abc.abstractmethod
    def resolve(self, dependency: str, *args) -> None:
        """Разрешает зависимости."""


class IMovingObj(abc.ABC):
    """Интерфейс для движущихся объектов."""

    @property
    @abc.abstractmethod
    def location(self) -> Point:
        """Возвращает местоположение объекта."""

    @location.setter
    @abc.abstractmethod
    def location(self, new_location: Point) -> None:
        """Изменяет местоположение объекта."""

    @property
    @abc.abstractmethod
    def velocity(self) -> Velocity:
        """Возвращает скорость объекта."""
