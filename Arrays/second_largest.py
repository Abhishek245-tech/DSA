def sec_largest(arr):
    if(len(arr) < 2):
        return None
    sl = arr[0] if arr[0] < arr[1] else arr[1]
    l = arr[0] if arr[0] > arr[1] else arr[1]
    if(len(arr) == 2):
        return sl
    for a in arr :
        if a >= l:
            sl = l
            l = a
        else:
            if a > sl:
                sl = a
    return sl


print(sec_largest([1,6,2,3,4,56,2,55,60,100]))

    