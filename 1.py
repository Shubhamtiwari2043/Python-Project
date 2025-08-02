# factorial number 
n=int(input("enter number: "))
fact = n

for i in range(1, n+1):
   fact*= i
   print(fact)



#nartural number 
for i in range(1, 11):
   print(i)

#odd  number 
n = int(input("Enter a limit: "))
for num in range(1, n+1):
    if num % 2 != 0:
       print(num)

#even number 
n = int(input("Enter a limit: "))
for num in range(2, n+1,2):
       print(num)

#define function
def func1():
    print("good day dear")

print(func1())