def maxAvg(arr,k):
    l=0
    r=k
    n=len(arr)
    sum=0
    for x in range(0,k):
        sum+=arr[x]
    maxsum = sum
    if(k==n):
        return sum/k
    while r<n:
        sum -= arr[l]
        sum += arr[r]
        if (sum>maxsum):
            maxsum =sum
        l+=1
        r+=1
    return sum/k


print(maxAvg([1,12,-5,-6,50,30],4))