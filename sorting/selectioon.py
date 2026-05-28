#select the min ele from the unsorted part of the array and
# swap it with the first element of the unsorted part of the array

def selection_sort(arr):
    n = len(arr)
    for i in range(0,n-1):
        min_idx = i
        for j in range(i,n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        t = arr[i]
        arr[i] = arr[min_idx]
        arr[min_idx] = t
    print(arr)

selection_sort([64, 25, 12, 22, 11])

