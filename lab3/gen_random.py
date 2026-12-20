import random


def gen_random(num_count, begin, end):
    # Генератор нечетных чисел (Вариант G1)
    count = 0
    while count < num_count:
        num = random.randint(begin, end)
        if num % 2 != 0:  # Проверка на нечетность
            yield num
            count += 1


if __name__ == '__main__':
    print("Генерация 5 нечетных чисел от 1 до 10:")
    print(list(gen_random(5, 1, 10)))
