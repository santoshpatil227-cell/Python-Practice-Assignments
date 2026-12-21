lst = [10, 20, 30]
tpl = (10, 20, 30)

lst[0] = 100
tpl[0] = 100

# This code will raise an error because tuples are immutable in Python. 
# Meaning their elements cannot be changed after they are created. 
# The line `tpl[0] = 100` will result in a `TypeError`.