def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)
    
print(fib(10))

def fib_iter(n):
    a=0
    b=1

    for i in range(n):
        a, b = b, a+b

    return a

print(fib_iter(10))

import time
start = time.perf_counter()
print(fib(35))
end = time.perf_counter()
print("Recursive time:", end-start)

start = time.perf_counter()
print(fib_iter(35))
end = time.perf_counter()
print("Iterative time:", end - start)


def sum_recur(n):
    if n == 0:
        return 0
    else:
        return n + sum_recur(n - 1)


def works(n):
    try:
        sum_recur(n)
        return True
    except RecursionError:
        return False


print(works(900))
print(works(5000))

low = 900
high = 5000

while low < high:
    mid = (low + high + 1) // 2

    if works(mid):
        low = mid
    else:
        high = mid - 1


print("Largest working n:", low)
print("Recursion limit:", sys.getrecursionlimit())

# The values are not exactly equal because other active
# function calls also contribute to the recursion depth.
