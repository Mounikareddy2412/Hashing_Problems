from collections import Counter
arr=[1,4,4,3,3]
freq=Counter(arr)
max_freq=max(freq.values())
smallest_Value=[key for key,value in freq.items() if value==max_freq]
print(min(smallest_Value))

#print(min([k for k in freq if freq[k] == max_freq]))
