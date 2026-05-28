def intersection(arr1,arr2):
   res = []
   v = [0]*len(arr2)
   for i in range(0,len(arr1)):
      for j in range(0,len(arr2)):
         if arr1[i] == arr2[j] and v[j] == 0:
            res.append(arr1[i])
            v[j] = 1
   print(res)


intersection([1,1,2,2,3,4],[1,2])