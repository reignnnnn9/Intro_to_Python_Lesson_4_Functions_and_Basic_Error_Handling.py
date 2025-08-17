#Without error handling
def divide_bad(a,b):
    return a/b

#print(divide_bad(10,0)) #Crashes program, cannot divide by 0


#With error handling
def divide_safe(a,b):
    try:
        result = a/b
        return result
    except ZeroDivisionError:
        return "Cannot divide by zero"
    
print(divide_safe(10,2))
print(divide_safe(10,0))


#Multiple exception typs
def convert_to_number(value):
    try:
        #Try converting to int first
        return int(value), "Integer"
    except ValueError:
        try:
            #If fails, try float
            return float(value), "Float"
        except ValueError:
            return None, "not a number"

print(convert_to_number("42"))      #(42, integer)
print(convert_to_number("3.14"))    #(3.14, float)
print(convert_to_number("Hello"))   #(None, not a number)


#Multiple expect blocks
# def process_user_input():
#     try:
#         age = int(input("Enter your age: "))
#         if age < 0:
#             raise ValueError("Age cannot be negative") #raise - creates error to validate?
#         return age, "Valid age entered"
    
#     except ValueError as e:
#         if "invaild literal" in str(e):
#             return None, "Please enter a number"
#         else:
#             return None, str(e) #Our custom error message
        
#     except KeyboardInterrupt: #KeybordInterrupt is ctrl+c
#         return None, "Input cancelled by user"
    
#     except Exception as e:
#         return None, f"Unexpected error: {e}" #This catches all other errors in this code
    
# print(process_user_input())


def get_valid_age():
    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        try:
            age = int(input(f"Enter age (attempt {attempts + 1}/{max_attempts}): "))
            #or use - if age > 0 and age < 120:
            if 0 <= age <= 120:
                return age, "Success"
            else:
                print("Age must be between 0 and 120")
        except ValueError:
            print("Please enter a valid number")

        attempts += 1

    return None, "Maximum attempts exceeded"

print(get_valid_age())


#List Operations Error Handling
def get_user_data(user_list, user_index):
    try:
        if not isinstance(user_list, list): #asking - is user_list a list?
            return None, "Database must be a list!"
        
        if user_index < 0 or user_index >= len(user_list):
            raise IndexError(f"User Index '{user_index}' not found")
            # return None, f"User Index '{user_index}' not found" - can also be used

        user_data = user_list[user_index]
        return user_data, "User data retrieved successfully"
    
    except IndexError as e:
        return None, str(e)
    
    except Exception as e:
        return None, f"Error retrieving user data: {e}"
    
print(get_user_data(["Steven","Alice","Gary"],2))
print(get_user_data(["Steven","Alice","Gary"],5))
print(get_user_data("Gary",5))