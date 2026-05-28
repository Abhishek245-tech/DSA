def move_zeros(arr):
    i = 0
    j = 1
    while j<len(arr) and i<len(arr):
        while i<len(arr) and arr[i]!=0:
            i+=1
        if(i>=len(arr)):
            print("no zeros")
            return
        j = i+1
        while j<len(arr) and arr[j] == 0 :
            j+=1
        if(j>=len(arr)):
            return
        t = arr[i]
        arr[i] = arr[j]
        arr[j] = t
    return arr

arr = [1,0,2,3,4,0,0,0,0,0,5,6]
move_zeros(arr)
print(arr)
