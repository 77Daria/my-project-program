data = [4, -30, 100, -100, 123, 1, 0, -1, -4]

if __name__ == '__main__':
    # 1. С использованием lambda-функции
    result = sorted(data, key=lambda x: abs(x), reverse=True)
    print("С lambda:", result)

    # 2. Без использования lambda-функции
    def abs_key(x):
        return abs(x)

    result_with_lambda = sorted(data, key=abs_key, reverse=True)
    print("Без lambda:", result_with_lambda)
print_result.py
def print_result(func):
    def wrapper(*args, **kwargs):
        print(func.__name__)
        result = func(*args, **kwargs)

        if isinstance(result, list):
            for item in result:
                print(item)
        elif isinstance(result, dict):
            for k, v in result.items():
                print(f"{k} = {v}")
        else:
            print(result)

        return result

    return wrapper


@print_result
def test_1():
    return 1


@print_result
def test_2():
    return 'ius'


@print_result
def test_3():
    return {'a': 1, 'b': 2}


@print_result
def test_4():
    return [1, 2]


if __name__ == '__main__':
    print('!!!!!!!!')
    test_1()
    test_2()
    test_3()
    test_4()
