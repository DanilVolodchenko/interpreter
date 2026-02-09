import pytest

from interfaces import ICommand
from commands import InitCommand, OrderCommand
from ioc import IoC

CORRECT_TEST_TOKEN = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjQ1NiJ9.xVuYsdJtXX2MnmYbJ3dWnEulG_bea-qhQfj8mSXZnEA'


@pytest.fixture(scope='function', autouse=True)
def initialize():
    cmd = InitCommand()
    cmd.execute()
    yield
    del cmd


class MockCommand(ICommand):
    storage = None

    def __init__(self, a):
        self.a = a

    def execute(self) -> None:
        self.update_storage(self.a)

    @classmethod
    def update_storage(cls, value):
        cls.storage = value


def test_order_command() -> None:
    """Тестирование команды OrderCommand."""

    input_data = {'id': '456', 'action': 'StartMove', 'initialVelocity': 2}

    IoC[ICommand].resolve('IoC.Register', 'StartMove', lambda a: MockCommand(a)).execute()
    IoC[ICommand].resolve('IoC.Register', 'OrderCommand', lambda a, b, c, d: OrderCommand(a, b, c, d)).execute()
    order_command = IoC[ICommand].resolve(
        'OrderCommand', CORRECT_TEST_TOKEN, input_data['id'], input_data['action'], input_data['initialVelocity']
    )
    order_command.execute()

    result = MockCommand.storage
    expected_result = 2

    assert result == expected_result, f'Некорректное значение, ожидалось - {expected_result}, результат - {result}'


def test_has_no_access_order_command() -> None:
    """Тестирование команды OrderCommand."""

    input_data = {'id': '567', 'action': 'StartMove', 'initialVelocity': 2}

    IoC[ICommand].resolve('IoC.Register', 'StartMove', lambda a: MockCommand(a)).execute()
    IoC[ICommand].resolve('IoC.Register', 'OrderCommand', lambda a, b, c, d: OrderCommand(a, b, c, d)).execute()
    order_command = IoC[ICommand].resolve(
        'OrderCommand', CORRECT_TEST_TOKEN, input_data['id'], input_data['action'], input_data['initialVelocity']
    )
    with pytest.raises(Exception):
        order_command.execute()
