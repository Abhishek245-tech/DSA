#get the count of given number in the list

def getCount(arr, num):
    hash_map = {}
    for i in arr:
       hash_map[i] = hash_map.get(i, 0) + 1
    return hash_map.get(num, 0)
def getHighest(arr):
    hash_map = {}
    hi = arr[0]
    hc = 1
    for i in arr:
      hash_map[i] = hash_map.get(i, 0) + 1
      if hash_map[i] > hc:
            hi = i
            hc = hash_map[i]
    return hi
