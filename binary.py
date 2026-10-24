def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
        print(f'{low}, {high}, {mid}, {arr[mid]}')

    return -1

print(binary_search([2,4,6,8,10,12,14,16,18,20],14))
print(binary_search([2,4,6,8,10,12,14,16,18,20],2))
print(binary_search([2,4,6,8,10,12,14,16,18,20],7))