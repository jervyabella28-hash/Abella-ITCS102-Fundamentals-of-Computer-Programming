#Anatomy of Factorials

def my_factorial (sagot):
    fact = 1
    for x in range (sagot, 0 , -1):
        fact *= x
    return fact

def greet_me (name):
    bati = "Hi" + name
    return bati

def box (num):
    for x in range (num +1):
        for y in range (num +1):
            if x == 0 or y == 0 or x == num or y == num:
                print (y, end = " ")
            else:
                print(" ", end = " ")
        print()

print("output", my_factorial(5))
print("output", my_factorial(4))
print("output", my_factorial(3))
print("output", my_factorial(2))

box(6)