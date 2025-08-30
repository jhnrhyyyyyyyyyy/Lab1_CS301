# Imperative
numbers = [1, 2, 3, 4, 5, 6]
result = []
for n in numbers:
    if n % 2 == 0:
        result.append(n**2)
print(result)

# Functional
numbers = [1, 2, 3, 4, 5, 6]
result = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers)))
print(result)

"""
Explanation:
- The imperative way uses a loop and if-statement to check each number and add its square if even.
- The functional way uses filter() to pick even numbers and map() to square them.
- Both give the same result [4, 16, 36] but use different programming styles.
"""
