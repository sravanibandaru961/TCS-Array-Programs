n=int(input())
a=list(map(int,input().split()))
print(a)
d=[]
for i in a:
    if i not in d:
       d.append(i)
    else:
        print(i,end=" ")