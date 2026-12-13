import sys

a = 10
b = 10.5
c = "Python"
d = True
e = [10, 20, 30]

print("Integer memory:", sys.getsizeof(a), "bytes")
print("Float memory:", sys.getsizeof(b), "bytes")
print("String memory:", sys.getsizeof(c), "bytes")
print("Boolean memory:", sys.getsizeof(d), "bytes")
print("List memory:", sys.getsizeof(e), "bytes")