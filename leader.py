n=int(input())
a=list(map(int,input().split()))
print(a)
for i in range(len(a)):
        if a[i]>=max(a[i:]):
            print(a[i])