import pytest


@pytest.fixture
def mock_example_command():
    class ExampleCommand:
        def __init__(self, a):
            self.a = a

        def execute(self):
            print(self.a)
            return self.a

    return ExampleCommand

