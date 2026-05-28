def par(arr, l, r):
    i = l + 1
    j = r
    p = arr[l]  
    while True:
        while i <= r and arr[i] <= p:  
            i += 1
        while j > l and arr[j] > p: 
            j -= 1
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]  
        else:
            break
    arr[l], arr[j] = arr[j], arr[l]  
    return j

def quicksort(arr, l, r):
    if l < r:
        j = par(arr, l, r)
        quicksort(arr, l, j - 1)  
        quicksort(arr, j + 1, r)

a = [10, 1, 3, 2, 7, 5, 3, 4, 9, 8]
quicksort(a, 0, len(a) - 1) 
print(a)
