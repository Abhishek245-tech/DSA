#merge sort -> divide the array into two halves,
#  sort the two halves and then merge the sorted halves
#there are 2 phases of merge sort 1. divide and 2. merge

def merge_sort(arr,l,r):
    if(l>=r):
        return
    mid = (l+r)//2
    merge_sort(arr,l,mid)
    merge_sort(arr,mid+1,r)
    merge(arr,l,mid,r)

def merge(arr,l,mid,r):
    sorted = []
    i = l
    j = mid+1
    while i <= mid and j <= r:
        if arr[i] < arr[j]:
            sorted.append(arr[i])
            i+=1
        else :
            sorted.append(arr[j])
            j+=1
    while i<=mid:
        sorted.append(arr[i])
        i+=1
    while j<=r:
        sorted.append(arr[j])
        j+=1
    b=l
    for a in sorted:
        arr[b] = a
        b+=1
    

arr = [1,2,3,1,2,3,4,3,1]
merge_sort(arr,0,len(arr)-1)
print(arr)