def percentage(part,total):
    assert total>0, "Total must be positive"

    assert part>=0 and part<=total, "part out of range"

    percentage = 100*part/total

    return percentage


print(percentage(30, 40))
#print(percentage(5, 0))
print(percentage(50, 40))