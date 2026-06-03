n=int(input())
a=list(map(int,input().split()))
sum=int(input())
for i in range(len(a)):
    for j in range(i,len(a)-1):
        if a[i]+a[j]==sum:
            print(a[i],a[j])
            break