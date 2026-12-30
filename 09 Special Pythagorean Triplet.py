# A Pythagorean triplet is a set of three natural numbers a < b < c for which a^2 + b^2 = c^2.
# For example 3^2 + 4^2 = 9 + 16 = 25 = 5^2
# There exists exactly one Pythagorean triplet for which a + b + c = 1000
# Find the product abc

import math

a=False
for i in range(1,1000):
    for j in range(1,1000):
        c = math.sqrt((i**2 + j**2))
        if i+j+c == 1000:
            print(i,j,c)
            print(i**2,j**2,c**2)
            print(i*j*c)
            a=True
            break
    if a:
        break