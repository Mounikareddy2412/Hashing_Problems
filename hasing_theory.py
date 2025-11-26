"""arr=[1,2,1,3,2]
q=[1,3,4,2,10]
freq={}
for num in arr:
    freq[num]=freq.get(num,0)+1
for q1 in q:
    print(q1,"appears",freq.get(q1,0),"times")"""
from collections import Counter
arr=[1,2,1,3,2]
q=[1,2,3,4,5]
freq=Counter(arr)
for q1 in q:
    print(q1, "appears", freq.get(q1, 0), "times")


