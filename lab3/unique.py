class Unique(object):
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.seen = set()
        # Для варианта U1 игнорирование регистра включено всегда
        self.ignore_case = True

    def __next__(self):
        while True:
            item = next(self.items)

            # Если элемент строка, приводим к нижнему регистру для проверки
            check_val = item.lower() if isinstance(item, str) else item

            if check_val not in self.seen:
                self.seen.add(check_val)
                return item  # Возвращаем оригинальное значение (первое встреченное)

    def __iter__(self):
        return self


if __name__ == '__main__':
    # Тест из задания
    data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print("Уникальные элементы (регистр не важен):")
    print(list(Unique(data)))
