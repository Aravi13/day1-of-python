def common(n,arr1,arr2,):
    com=[]
    i=0
    while i<len(arr1):
        j=0
        while j<len(arr2):
            if arr1[i]==arr2[j]:
                com.append(arr1[i])
                break
            j+=1
        i+=1
    return com

n=int(input())
arr1=list(map(int,input().split()))
arr2=list(map(int,input().split()))
s=common(n,arr1,arr2)
print(s)

