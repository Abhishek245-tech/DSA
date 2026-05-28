def insertion_sort(arr):
    n = len(arr)
    for i in range(1,n):
        for j in range(i,0,-1):
            if arr[j] < arr[j-1]:
                t = arr[j-1]
                arr[j-1] = arr[j]
                arr[j] = t
            else:
                break
    print(arr)

insertion_sort([12, 11, 13, 5, 6,-18,-100])