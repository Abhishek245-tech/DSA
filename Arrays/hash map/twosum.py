def twosum(arr,target):
    hashTable = {}
    i = 0
    while i<len(arr):
        diff = target - arr[i]
        if(diff in hashTable):
            return [hashTable[diff],i]
        else:
            hashTable[arr[i]]=i
        i+=1
print(twosum([1,2,3,4,5],6))