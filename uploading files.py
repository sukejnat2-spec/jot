from concurrent.futures import ThreadPoolExecutor
import time
from random import randint

def download(filename):
    time.sleep(randint(1, 4))
    return f'Загружен {filename}.zip '

file = ['file1', 'file2', 'file3', 'file4', 'file5', 'file6', 'file7', 'file8', 'file9', 'file10']
start = time.time()
for f in file:
    print(download(f))

print(f'Последовательно: {time.time()-start:.2f} seconds')

start = time.time()
with ThreadPoolExecutor(max_workers= 7) as executor:
    result = executor.map(download, file)
    for r in result:
        print(r)

print(f'Параллельно: {time.time()-start:.2f} seconds')




