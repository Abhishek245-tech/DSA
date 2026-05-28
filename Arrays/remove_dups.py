#remove duplicates from a sorted array 
def remove_dups(arr):

    j = 1
    # for i in range(0,len(arr)):
    #     while j<=len(arr)-1 and arr[j] == arr[i]  :
    #         j+=1
    #     if j <= len(arr)-1:
    #         arr[i+1] = arr[j]

    #second approach

    j=1
    for i in range(1,len(arr)):
        if arr[i] != arr[i-1]:
            arr[j] = arr[i]
            j+=1
    

arr = [1,1,2,3,4,4,4,5,6,6,7]
remove_dups(arr)
print(arr)
