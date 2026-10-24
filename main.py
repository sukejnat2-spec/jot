from dataclasses import dataclass
import shelve
import hashlib
import json
from datetime import datetime

@dataclass
class Userdata:
    name: str
    password: str

    def register(self):
        key = hashlib.pbkdf2_hmac('sha256', self.password.encode(), b'password', 777)
        with shelve.open('userdata') as db:
            db[self.name.capitalize()] = key
        print(f'Registered {self.name.capitalize()}!\n')

    def enter(self):
        with shelve.open('userdata') as db:
            if self.name.capitalize() in db:
                key = hashlib.pbkdf2_hmac('sha256', self.password.encode(), b'password', 777)

                if db[self.name.capitalize()] == key:
                    print(f'Добро пожаловать {self.name.capitalize()}!')

                else:
                    print('Неверный пароль')
            else:
                print('Пользователь не найден')

    def add_note(self):
        nam  = self.name.capitalize()
        text = input('enter your text: ')
        date =  datetime.now().strftime('%d.%m.%Y.%H.%M')
        note_date = {'author': nam,
                     'text': text,
                     'date': date}

        try:
            with open('notes.json', 'r', encoding= 'utf-8') as f:
                notes = json.load(f)
        except FileNotFoundError:
            notes = []

        notes.append(note_date)
        with open('notes.json', 'w', encoding= 'utf-8') as f:
            json.dump(notes, f, ensure_ascii=False, indent=4)

    def show_notes(self):
        with open('notes.json', 'r', encoding= 'utf-8') as notes:
            total = json_data = json.load(notes)
            for t in total:
                print(f'{t['author']} | {t['text']} | {t['date']}')

    def statistic(self):
        print('===Статистика===\n')
        with shelve.open('userdata') as db:
            print(f'Всего пользователей: {len(db)}')

        with open('notes.json', 'r', encoding= 'utf-8') as notes:
            n = json.load(notes)

            print(f'Всего заметок: {len(n)}')
            for nota in n:
                if nota['author'] == self.name:
                    print(f'Твои заметки: {nota["author"]} | {nota["text"]} | {nota["date"]}')



while True:
    print('1.Зарегистрироваться'
          '\n2.Войти'
          '\n3.Добавить заметку'
          '\n4.Показать заметки'
          '\n5.Статистика'
          '\n6.Выход')

    choice = input('Enter your choice: ')
    if choice == '1':
        u = Userdata(name=input('Enter name: '), password=input('Enter password: '))
        u.register()

    elif choice == '2':
        name = input('Enter name: ')
        password = input('Enter password: ')
        u = Userdata(name=name, password=password)
        u.enter()

    elif choice == '3':
        u = Userdata(name=input('Enter name: '), password= 'pass')
        u.add_note()

    elif choice == '4':
        try:
            u = Userdata(name='pass', password= 'pass')
            u.show_notes()
        except FileNotFoundError:
            print('Файл не найден')

    elif choice == '5':
        u = Userdata(name=input('Enter name: ') , password= 'pass')
        u.statistic()

    else:
        break