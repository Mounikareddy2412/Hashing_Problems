from collections import Counter
arr=[1,2,1,3,2,1]
freq=Counter(arr)
result=[[k,v] for k,v in freq.items()]
print(result)