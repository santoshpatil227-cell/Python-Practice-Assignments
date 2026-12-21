ba = bytearray([65, 66, 67])
ba[0] = 97
print(ba)

# The output will be:
# bytearray(b'aBC')

# In Python, the `bytearray` type represents a mutable sequence of bytes.

# 65 (A) is replaced with 97 (a) in the bytearray, resulting in `bytearray(b'aBC')`.

# This conversion is possible because the `bytearray` type allows for modification of its elements, unlike the `bytes` type which is immutable.