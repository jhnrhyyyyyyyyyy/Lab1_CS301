x = "global"

def outer():
    y = "outer local"
    def inner():
        nonlocal y
        y = "changed inside inner"
        print(x, y)
    inner()
    print(y)

outer()

"""
Explanation:
- Added 'nonlocal y' so the inner function can change y in outer.
- Without nonlocal, y inside inner would be treated as a new variable.
- This shows that variables can be changed in outer functions if declared nonlocal.
"""
