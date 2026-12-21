ba = bytearray([65, 66, 67])
ba[0] = 68
print(ba)
print(type(ba))

# The output will be:
# bytearray(b'DBC')
# <class 'bytearray'>

# In Python, the `bytearray` type represents a mutable sequence of bytes.