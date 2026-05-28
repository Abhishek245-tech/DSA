def brute_rotate(arr, k):
    k = k % len(arr)
    temp = []
    for h in range(0,k):
        temp.append(arr[h])
    print(temp)
    for i in range(k,len(arr)):
        arr[i-k] = arr[i]
    for j in range(len(arr)-k , len(arr)):
        arr[j] = temp[j-i-1]
    print(arr)


#jingalaka most easiest way to rotate an array
def rev(arr,l,r):
    while l<r:
        t = arr[l]
        arr[l] = arr[r]
        arr[r] = t
        l+=1
        r-=1
    print("rotated",arr)


def opt_rotate(arr,k):
    k = k % len(arr)
    rev(arr,0,k-1)
    rev(arr,k,len(arr)-1)
    rev(arr,0,len(arr)-1)

opt_rotate([1,2,3,4,5,6] , 3)
