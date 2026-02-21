from functions.run_python_file import run_python_file


def test():
    res1 = run_python_file('calculator', 'main.py')
    res2 = run_python_file('calculator', 'main.py', ['3 + 5'])
    res3 = run_python_file('calculator', 'tests.py')
    res4 = run_python_file('calculator', '../main.py')
    res5 = run_python_file('calculator', 'nonexistent.py')
    res6 = run_python_file('calculator', 'lorem.txt')

    print(res1)
    print(res2)
    print(res3)
    print(res4)
    print(res5)
    print(res6)


if __name__ == '__main__':
    test()
