def sort_colors(arr):
    result = []
    count = {}
    for val in arr:
        count[val] = count.get(val, 0) + 1

    for val in (0, 1, 2):
        cnt = count.get(val)
        i = 0
        while i < cnt:
            result.append(val)
            i += 1
    return result

def optimal(arr):
    left = current = 0
    right = len(arr) - 1
    while current <= right:
        if arr[current] == 2:
            arr[current], arr[right] = arr[right], arr[current]
            right -= 1
        elif arr[current] == 0:
            arr[current], arr[left] = arr[left], arr[current]
            current += 1
            left += 1
        else: 
            current += 1
    return arr
