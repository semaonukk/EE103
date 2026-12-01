L = [3, "hello", 2.5, 7, "Python", 4.2]

def eliminate_integers(L):
 result = []
 for i in L:
     if type(i) != int:
         result.append(i)
 return result

print(eliminate_integers(L))

print(isinstance(3, int))