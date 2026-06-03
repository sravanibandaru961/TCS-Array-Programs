n=int(input())
a=list(map(int,input().split()))
print(a)
set=()
for i in a:
    if i not in set:
        print(i)

        #or
n=int(input())
a=list(map(int,input().split()))
print(a)
dup=[]
for i in a:
    if i not in dup:
        print(i)
        dup.append(i)
print(dup)

     #using set
n=int(input())
a=list(map(int,input().split()))
s=list(set(a))
print(s)
