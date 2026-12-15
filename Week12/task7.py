def series(R):
    if len(R) == 0:
        return 0
    else:
        return R[0]+ series(R[1:])

print(series([100,220,330]), series([]))
