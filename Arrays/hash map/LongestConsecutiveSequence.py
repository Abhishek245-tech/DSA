def LongestConsecutiveSequence(arr):
    ht = {}
    for x in arr:
        if x-1 in ht:
            ht[x] = ht[x-1]+1
        else:
            ht[x]=1
    return ht
print(LongestConsecutiveSequence([1,4,44,2,3,5]))

