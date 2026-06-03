#list taken as array
n=int(input())
a=list(map(int,input().split()))
s=a[0]
for i in a:
    if i<s:
        s=i
print(s)

                    #(or)
import array as arr
a=arr.array('f',list(map(float,input().split())))
s=a[0]
for i in a:
    if i<s:
        s=i
print(s)