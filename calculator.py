def add (p, q):
    return p + q
def substract (p, q):
    return p - q
def multiply (p, q):
    return p * q
def divide (p, q):
    return p / q

print ("please select the operation you wat to perform:")
print ("1. add")
print ("2. subtract")
print ("3. multiply")
print ("4. divide")
choice = (input("enter your operation 1 2 3 or 4: "))

num_1 = int(input("enter the first number: "))
num_2 = int(input("enter the second number: "))

if choice == '1':
    print(num_1, "+", num_2, "=", add(num_1, num_2))
elif choice == '2':
    print(num_1, "-", num_2, "=", substract (num_1, num_2))
elif choice == '3':
    print(num_1, "*", num_2, "=", multiply (num_1, num_2))
elif choice == '4':
    print(num_1, "/", num_2, "=", divide (num_1, num_2))
else:
    print("invalid input")