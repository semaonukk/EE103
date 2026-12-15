def normalize(L):
    assert len(L)>0, "Empty list"
    maximum = max(L)
    result = [round(i/maximum,2) for i in L]

    return result

print(normalize([2,4,5]))

try:
    print(normalize([]))
except AssertionError as e:
    print("Error:",e)