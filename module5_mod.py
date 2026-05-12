class NumberStore:
    def __init__(self):
        self._numbers = []

    def add_number(self, number: int) -> None:
        self._numbers.append(number)

    def add_numbers_from_input(self, count: int) -> None:
        for _ in range(count):
            self.add_number(int(input()))

    def find_first_index(self, target: int) -> int:
        for index, value in enumerate(self._numbers, start=1):
            if value == target:
                return index
        return -1
