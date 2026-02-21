def rest(name, age):
    print(name, age)


dic = {
    'name': 'Arun',
    'age': 22
}

rest(**dic)
