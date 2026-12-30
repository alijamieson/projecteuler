# find the sum of primes below 2,000,000

a = 0
l = []
for i in range(2 , 2000001):
    if i == 2:
        a += i
        l.append(i)
    else:
        t = True
        for j in l:
            m = j
            if i % j != 0:
                continue 
            else:
                t = False
                break
        if t :
            l.append(i)
            a += i
    print(l[-1])
print(a)