n=int(input())
a=list(map(int,input().split()))
b=len(a)-1
for i in range(1,b+1):
    if i not in a:
        print(i,end=" ")