def merge(arr,l,m,r):
    n1 = m-l+1
    n2 = r-m
    lrr = [0]*n1
    rrr = [0]*n2
    for x in range(0,n1):
        lrr[x] = arr[l+x]
    for x in range(0 , n2):
        rrr[x] = arr[m+1+x]
    i=0
    j=0
    k=l
    while i<n1 and j<n2:
        if(lrr[i]>rrr[j]):
            a[k] = rrr[j]
            j+=1
        if(lrr[i]<rrr[j]):
            a[k] = lrr[i]
            i+=1
        k+=1
    while i<n1:
        a[k] = lrr[i]
        i+=1
        k+=1
    while j<n2:
        a[k] = rrr[j]
        j+=1
        k+=1



def mergesort(arr,l,r):
    if(l<r):
        m = (l+r)//2
        mergesort(arr,l,m)
        mergesort(arr,m+1,r)
        merge(arr,l,m,r)



a = [10, 1, 3, 2, 7, 5, 3, 4, 9, 8]
mergesort(a,0,len(a)-1)
print(a)