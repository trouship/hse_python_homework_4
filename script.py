documents = [
 {'type': 'passport', 'number': '2207 876234', 'name': 'Василий Гупкин'},
 {'type': 'invoice', 'number': '11-2', 'name': 'Геннадий Покемонов'},
 {'type': 'insurance', 'number': '10006', 'name': 'Аристарх Павлов'}
]

directories = {
 '1': ['2207 876234', '11-2'],
 '2': ['10006'],
 '3': []
}

def find_owner(doc_num):
    for doc in documents:
        if doc['number'] == doc_num:
            return doc['name']

    return 'владелец не найден'

def find_place(doc_num):
    for dir in directories:
        for doc in directories[dir]:
            if doc == doc_num:
                return dir

    return 'полка не найдена'

while True:
    inp = input("Введите команду: ")
    if inp == "q":
        break

    if inp == "p":
        num = input("Введите номер документа: ")
        doc_owner = find_owner(num)
        print(f'Результат:\nВладелец документа: {doc_owner}')
    elif inp == 's':
        num = input("Введите номер документа: ")
        doc_place = find_place(num)
        print(f'Результат:\nДокумент хранится на полке: {doc_place}')
    else:
        print('Неизвестная команда')
