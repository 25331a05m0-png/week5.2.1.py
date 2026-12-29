n = int(input("enter number: "))
a, b = 1, 1  
print("fibonacci series:")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
