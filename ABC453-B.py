T, X = map(int, input().split())
data_ls = list(map(int,input().split()))
ans_ls = []
hikaku_a = -9999
for d,a in enumerate(data_ls):
    if abs(hikaku_a - a) >= X:
        ans_ls.append([d,a])
        hikaku_a = a

for d,a in ans_ls:
    print(d,a)
