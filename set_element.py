class NumberSet:
    def __init__(self, numbers):
        if not numbers:
            raise ValueError("Набор чисел не может быть пустым")
        self.numbers = numbers

    def sum(self):
        return sum(self.numbers)

    def average(self):
        return sum(self.numbers) / len(self.numbers)

    def maximum(self):
        return max(self.numbers)

    def minimum(self):
        return min(self.numbers)

    def add_number(self, number):
        self.numbers.append(number)

    def remove_number(self, number):
        if number in self.numbers:
            self.numbers.remove(number)
        else:
            raise ValueError(f"Число {number} не найдено в наборе")

    def __str__(self):
        return f"NumberSet({self.numbers})"