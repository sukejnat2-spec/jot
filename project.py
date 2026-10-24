import sqlite3
from datetime import datetime

connection = sqlite3.connect('notetakingManager.db')
cursor = connection.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT NOT NULL,
    data TEXT NOT NULL
    )
''')
class Note:
    def __init__(self):
        self.text = None
        self.data = None


class User(Note):

    def add_note(self):
        self.text = input('Введите заметку: ')
        self.data =  str(datetime.now())
        cursor.execute(
           "INSERT INTO users (text, data) VALUES (?, ?)",
            (self.text, self.data)

        )

        connection.commit()
        print(f'Заметка ({self.text}) добавлена в базу данных')

    @staticmethod
    def show_notes():
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()

        for row in rows:
            print(f'Заметки - {row}')

    @staticmethod
    def delete_note():
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()

        if not rows:
            print('Заметок пока нет!')
            return

        for row in rows:
            print(f'ID: {row[0]} | Заметка: - {row[1]} | Дата: - {row[2]}')

        note_id = input('Введите ID заметки для удаления: ')

        if not note_id.isdigit():
            print('Нужно ввести число!')

        cursor.execute("DELETE FROM users WHERE id = ?", (note_id,))
        connection.commit()

        if cursor.rowcount > 0:
            print(f'Заметка с ID {note_id} удалена.')

        else:
            print(f'Заметка с ID {note_id} не найдена.')



c = User()
while True:
    print('\n1.Добавить новую заметку!'
          '\n2.Посмотреть список всех заметок!'
          '\n3.Удалить заметку по номеру'
          '\n4.Выйти из программы')
    try:

        choice = int(input('Выберите пункт: '))
    except ValueError:
        print('Нужно ввести число!')
        continue

    if choice == 1:
        c.add_note()

    elif choice == 2:
        c.show_notes()

    elif choice == 3:
        c.delete_note()

    elif choice == 4:
        break

    else:
        print('Такого пункта нету!')


connection.close()
