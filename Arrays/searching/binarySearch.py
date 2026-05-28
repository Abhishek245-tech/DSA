def binarySearch(arr,n,key):
    l = 0
    r = n-1
    

    
    
    ans=-1
    
    while l<=r:
        mid = (l+r)//2
        
        if(arr[mid]==key):
            return mid
        elif(arr[mid]<key):
            l=mid+1
        else:
            r=mid-1
    return "the element doesn't exist"
    
arr = [27,33,35,45,48,49,50]
res = binarySearch(arr,len(arr),50)
print(res)