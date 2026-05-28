def threeSum(arr,k):
    res=[]
    arr.sort()
    for i in range(0,len(arr)):
        x=i+1
        y=len(arr)-1
        while x<y:
            sum = arr[i]+arr[y]+arr[x]
            if(sum>k):
                y-=1
            elif(sum<k):
                x+=1
            else:
                res.append([arr[i],arr[x],arr[y]]) 
                y-=1
                x+=1
    return res



print(threeSum([1,2,3,4,5,6],8))







