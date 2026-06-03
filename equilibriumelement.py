n=int(input())
a=list(map(int,input().split()))
print(a)
for i in a:
    l=sum(a[i:])
    r=sum(a[:i+1])
    if l==r:
        print(i)
        break
