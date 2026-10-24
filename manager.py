import shelve
from contextlib import contextmanager, suppress
import time
import os

with shelve.open('myshelve') as db:
    db['name1'] = 'maga'
    db['name2'] = 'saida'

@contextmanager
def shelf():
    start = time.time()
    with shelve.open('myshelve') as file:
        yield file

    end = time.time()
    total = end - start
    print(f'Время выполнения:  {total}')

with shelf() as shelf:
    print(shelf['name1'])
    print(shelf['name2'])
