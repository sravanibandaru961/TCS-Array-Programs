n=int(input())
a=list(map(int,input().split()))
curent_sum=a[0]
maximum_sum=a[0]
for i in range(1,n):
    curent_sum=max(a[i],curent_sum+a[i])
    maximum_sum=max(maximum_sum,curent_sum)
print(maximum_sum)
