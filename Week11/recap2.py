def make_adder(n):
    def add(x):
        return x+n
    return add

grades = [45, 78, 92, 33, 60, 85, 51, 99]
add5 = make_adder(5)
add10=make_adder(10)

print(add5(3))
print(add10(3))


print(make_adder(2)(3))

def apply_to_all(L,f):
   
        return [f(i) for i in L]
    


print(apply_to_all([1, 2, 3], add5))
print(apply_to_all([-1, 2, -3], abs))

add7=make_adder(7)
print(apply_to_all(grades,add7))

print(apply_to_all(grades, make_adder(7)))