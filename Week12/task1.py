def sum_iter(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print(sum_iter(5))

def sum_recur(n):
    if n == 0:
        return 0
    else:
        return n + sum_recur(n-1)

print(sum_recur(5))

for n in range(1,11):
    print(n, sum_iter(n), sum_recur(n), sum_iter(n)== sum_recur(n))
