# def greet_person(fname,lname):
#     print(f"Hello {fname} {lname}!")

# greet_person(input("Please enter your first name: "))

# def greet_title(lname, title="Mr./Ms."):
#     print(f"Hello, {title} {lname}")


#Create a function that calculates compound interest with default values
def compound_interest(principal, rate=0.05, years=1):
    result = principal * (1 + rate) ** years # ** is to the power
    return result #return is used here to manipulate function, print doesn't work

interest = compound_interest(3000)
print(interest)

#Create a function that returns both quotient and remainder of division
def divide_with_remainder(a,b):
    quotient = a//b
    remainder = a%b # % gives remainder of values
    return quotient, remainder

division = divide_with_remainder(10,3)
print(division)