def to_binary(n):
    if n < 2:
        return str(n)
    else:
        return to_binary(n//2) + str(n%2)

print(to_binary(13), to_binary(0),to_binary(255))

for n in [13,0,255]:
    print(to_binary(n), bin(n)[2:], to_binary(n) == bin(n)[2:])