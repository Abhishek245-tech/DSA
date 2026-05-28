def getp(arr,l,r):
   p = arr[l]
   i = l+1
   j = r
   while i<=j:
       while i<=j and arr[i] <= p:
           i+=1
       while i<=j and arr[j] > p:
           j-=1
       if i < j:
        arr[i], arr[j] = arr[j], arr[i]
   temp = arr[l]
   arr[l] = arr[j]
   arr[j] = temp
   return j
       

def quicksort(arr,l,r):
    if l<r:
        p = getp(arr,l,r)
        quicksort(arr,l,p-1)
        quicksort(arr,p+1,r)


arr = [3,2,4,1,5,6,9,0,7,6,1]
quicksort(arr,0,len(arr)-1)
print(arr)






#there is bug in this find it and solve it properly 
