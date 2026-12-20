import json
from print_result import print_result
from cm_timer import cm_timer_1
from unique import Unique
from field import field


# Открываем файл с данными
with open('data_light.json', encoding='utf-8') as f:
    data = json.load(f)


# f1: уникальные, сортировка по алфавиту в обратном порядке (Вариант P1)
@print_result
def f1(arg):
    return sorted(list(Unique(field(arg, 'job-name'), ignore_case=True)), reverse=True)


# f2: filter, начинается с «инженер» (Вариант P1)
@print_result
def f2(arg):
    return list(filter(lambda x: x.lower().startswith('инженер'), arg))


# f3: map, + « с опытом SQL» (Вариант P1)
@print_result
def f3(arg):
    return list(map(lambda x: f"{x} с опытом SQL", arg))


# f4: zip, зарплата 80 000–150 000 (Вариант P1)
@print_result
def f4(arg):
    import random
    return {job: random.randint(80000, 150000) for job in arg}


if __name__ == '__main__':
    with cm_timer_1():
        f4(f3(f2(f1(data))))
