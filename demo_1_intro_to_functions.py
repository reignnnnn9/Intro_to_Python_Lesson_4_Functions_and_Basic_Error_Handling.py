#Basic Function Syntax
def function_name(): #def - define
    print("Hello World")

function_name() #function call - write name of function and ()

def greet_person(name): #(name) - is parameter
    print(f"Hello {name}")

#Calling a function
greet_person("Alice")
greet_person("Bob") #("Bob") - is an argument

#num1 = 10 #global scope - variable created outside of function

#Required parameters
def add_numbers(a,b):
    result = a+b #local scope - variable inside function 
    print(f"{a} + {b} = {result}")

add_numbers(5, 10)
add_numbers(5, 120)
#add_numbers(30)

#Optional parameters
def greet_with_title(name, title="Mr./Ms."):
    print(f"Hello, {title} {name}")

greet_with_title("Alice")
greet_with_title("Alice","Mrs.")

#Multipe parameters
def create_profile(name, age, city="Unknown"):
    print(f"Name: {name}")
    print(f"Ave: {age}")
    print(f"City: {city}")

create_profile("Alice",25)
create_profile("Bob",30,"New York")

#Functions without a return (returns None)
def print_sum(a,b):
    result = a+b
    print(f"Sum is {result}")

#Functions with a return
def calculate_sum(a,b):
    result = a+b
    return result

print_sum(4,9)

#Using return values
total = calculate_sum(5,8)
print(f"The total is {total}")

#Return with message
def divide_safely(a,b):
    if b == 0:
        return "Cannot divide by 0"
    else:
        return a/b
    
result1 = divide_safely(10,2)
result2 = divide_safely(10,0)

print(result1)
print(result2)