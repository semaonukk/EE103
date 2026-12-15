'''def fact(n):
    if n ==0:
        return 1
    else:
        return n* fact(n-1)

try:
    print(fact(0))
except RecursionError as e:
    print(e)

print(fact(0))
print(fact(5))
'''

def fact(n):
    assert n>= 0, "n must be non-negative"

    if n==0:
        return 1
    else:
        return n*fact(n-1)

try:
    print(fact(-2))
except AssertionError as e:
    print(e)