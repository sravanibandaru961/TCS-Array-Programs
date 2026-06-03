n = int(input())
pairs = []
for i in range(n):
    a, b = map(int, input().split())
    pairs.append((a, b))
for i in range(n):
    for j in range(i , n):
        if pairs[i][0] == pairs[j][1] and pairs[i][1] == pairs[j][0]:
            print(pairs[i])

