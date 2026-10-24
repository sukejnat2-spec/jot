import array
import random
import sys

numbers = [random.randint(1, 333) for _ in range(20)]
arr = array.array('i', numbers)
lst = list(arr)

arr.append(3)

print(f'Размер array: {sys.getsizeof(arr)} bytes')
print(f'Размер list: {sys.getsizeof(lst)} bytes')

try:
    arr.append()
except TypeError:
    print('Тольок целые числа!')
