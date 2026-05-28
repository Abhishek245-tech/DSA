def maxPoints(arr,k):
    max = 0
    for x in range(0 , k):
        max = max + arr[x]
    j=k-1
    i=len(arr)-1
    temp = max 
    while j>0:
        temp = temp - arr[j]
        temp = temp + arr[i]
        if(temp>max):
            max=temp 
        i-=1
        j-=1
    return max
max = maxPoints([4,3,1,0,1,2,3,0],4)

print(max)