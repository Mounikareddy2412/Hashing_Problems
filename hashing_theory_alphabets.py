s="abceABc"
freq={}
for i in s:
    freq[i]=freq.get(i,0)+1
q=int(input("How many queries"))
while(q>0):
    ch=input("enter a character")
    print(ch,"appears",freq.get(ch,0),"times")
    q=q-1
