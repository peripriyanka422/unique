def findunique(arr):
    d={}
    for i in range(len(arr)):
        if arr[i] in d:
            d[arr[i]]+=-1
        else:
            d[arr[i]]=-1
    for key,value in d.items():L
        if value==1:
            return key
 arr=[1,2,4,1,5,5,6,7,1,9]
 print(findunique(arr))
    
    