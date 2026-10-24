import zipfile
import os

archive_name = 'project_archive.zip'

folder_to_zip = '.'
def archive():

    with zipfile.ZipFile(archive_name, 'w', compression=zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(folder_to_zip):
            for file in files:
                if file == archive_name:
                    continue

                full_path = os.path.join(root, file)
                relative_path = os.path.relpath(full_path, folder_to_zip)
                zipf.write(full_path, relative_path)
        print(f'Архив создан: {relative_path}')

    original = sum(
        os.path.getsize(os.path.join(root, f))
        for root, dirs, files in os.walk(folder_to_zip)
        for f in files
        if f != archive_name
    )
    compressed = os.path.getsize(os.path.join(archive_name))
    saved = 100 - (compressed / original * 100)
    print(f'До: {original} байт')
    print(f'После: {compressed} байт')
    print(f'Секономили: {saved:.0f}%')

def unarchive():
   try:
       with zipfile.ZipFile(archive_name, 'r') as zipf:
            zipf.extractall(folder_to_zip)
            print(zipf.namelist())
   except FileNotFoundError:
       print('файл не найден')

while True:
    print('1.Создать архив'
          '\n2.Распаковать архив'
          '\n3.Показать содержимое архива'
          '\n4.выход')
    choice = input('Enter your choice: ')

    if choice == '1':
        archive()

    elif choice == '2':
        unarchive()

    elif choice == '3':
        if os.path.exists(archive_name):
            with zipfile.ZipFile(archive_name, 'r') as zipf:
                print('Содержимое архива:')
                for info in zipf.infolist():
                    print(f'- {info.filename} ({info.file_size}) байт')

        else:
            print('Архив не найден')

    elif choice == '4':
        break
