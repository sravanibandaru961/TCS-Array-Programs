n=int(input())
a=list(map(int,input().split()))
k=int(input())
print(a)
print(a[-k:])   #using slicing
print(a[:k+1])
print(a[-k:]+a[:k+1])
print(a[-k:]+a[:-k])
