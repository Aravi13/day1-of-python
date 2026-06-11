list1=[1,2,3,4,5]
list2=[3,4,5,6,7]
common=[]
i=0
while i<len(list1):
    j=0
    while j<len(list2):
        if list1[i]==list2[j]:
            common.append(list1[i])
            break
        j+=1
    i+=1
print(common)
