from typing import Union
def combine(a: Union[int, str], b: Union[int, str]) -> Union[int, str]:
    if type(a) == type(b):
        return a + b
    else:
        raise TypeError("Arguments must be the same type")

print(combine(5, 10))        # works (numbers)
print(combine("Hi ", "Bob")) # works (strings)
print(combine("Hi", 5))      # error (different types)

"""
Explanation:
- The function now checks if both inputs are the same type.
- If both are numbers, it adds them. If both are strings, it joins them.
- If one is a number and the other a string, it gives an error.
- Python does not allow adding int and str together.
"""
