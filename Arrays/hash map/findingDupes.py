def findBlackSheep(arr,n):
    ht = {}
    dupes = set()
    for i,x in enumerate(arr):
        if(x in ht):
            dupes.add(x)
        else:
            ht[x] = i
    return dupes

def countele(arr,n):
    ht = {}
    for i,x in enumerate(arr):
        if(x in ht):
            ht[x]+=1
        else:
            ht[x]=1
    return ht



print(findBlackSheep([1,2,22,3,1,2,22,22,33,33,4,4,5,5,9,9],7))
print(countele([1,2,22,3,1,2,22,22,33,33,4,4,5,5,9,9],7))
