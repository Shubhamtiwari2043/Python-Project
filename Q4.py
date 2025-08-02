# Shubham Tiwari
def a(n):
    design = ""
    for row in range(7):
        for i in range(n):
            for col in range(5):
                if ((col==0 or col==4) and row!=0) or ((row==0 or row==3) and (col>0 and col<4)):
                      design = design + "*"
                else:
                      design = design + " " 
            if i == n-1:
                design = design + "\n"
            else:
                design += "  "
    design = design + " "
    return design

n = int(input("Enter no. of A's to be printed : "))
print(a(n))
