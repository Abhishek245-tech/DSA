def bubble_sort(arr):
    n = len(arr)
    for i in range(n-1,-1,-1):
        for j in range(0,i):
            if arr[j] > arr[j+1]:
                t = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = t
    print(arr)





bubble_sort([64, 34, 25, 12, 22, 11, 90])