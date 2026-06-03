n=int(input())
a=list(map(int,input().split()))
print(a)
dup=[]
for i in a:
    if i not in dup:
        print(i,a.count(i))
        dup.append(i)