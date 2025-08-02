# Shubham Tiwari

n1, n2 = 0, 1
for i in range(0, 11):
    n3 = n1 + n2
    n1 = n2
    n2 = n3
    n4 = n3 * n3
    if n4>169 : 
        print(n4,end=" ")