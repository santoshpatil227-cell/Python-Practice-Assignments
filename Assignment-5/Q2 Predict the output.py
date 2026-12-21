b = bytes([65, 66, 67])
print(b)

# The output will be:
# b'ABC'
# In Python, the `bytes` type represents a sequence of bytes. 
# When you create a `bytes` object using a list of integers, each integer should be in the range of 0 to 255, 
# which corresponds to the ASCII values of characters. 
# In this case, the integers 65, 66, and 67 correspond to the ASCII characters 'A', 'B', and 'C', respectively. 
# Therefore, when you print the `bytes` object `b`, it displays as `b'ABC'`.