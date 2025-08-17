#Multiple return values

def get_name_parts(full_name):
    parts = full_name.split() #.split() - splits the string, if value to split isn't given default is the space.
    if len(parts) >= 2:
        first_name = parts[0] # 0 gives first value in list
        last_name = parts[-1] # -1 gives last value in list
        return first_name, last_name #two pull return
    else:
        return full_name, "Please provide first and last name seperated by a space."
#Unpacking return values    
first, last = get_name_parts("Alice Johnson")
print(f"First: {first}, Last: {last}")

#Keyword Arguments
def create_user(name, age, city, country="USA"):
    return f"{name} ({age}) {city}, {country}"

#Different ways to call w keyword arguments
user1 = create_user("Alice",25,"Seattle")
user1 = create_user(age=30, name="Bob", city="Boston") #using keywords order doesn't matter
user1 = create_user("Charlie", city="Toronto", age=35, country="Canada") #can mix but if you use keyword, keep using keywords

#Global variable
total_users = 0

def add_user(name):
    #Local Variable
    welcome_message = f"Welcome, {name}"
    print(welcome_message)
    return welcome_message

def increment_user_count():
    global total_users
    total_users += 1
    print(f"Total Users: {total_users}")

add_user("Alice")
increment_user_count()
add_user("Bob")
increment_user_count()
#print(welcome_mesage) this will cause an error because this is local variable to function add_user

def manage_users():
    user_count = 0 #Local to this function

    def add_user_local():
        nonlocal user_count
        user_count += 1
        return user_count

    return add_user_local

counter = manage_users()
print(counter())
print(counter())

#Validating info
def process_user_data_badly(user_list, name, email, age):
    #Validate data
    if not name or not email:
        print("Error: Missing required fields")
        return False, "Missing required fields"
    
    #Process data
    name = name.title()
    email = email.lower()

    #Add to user list
    user_info = f"{name}, {email}, {age}"
    user_list.append(user_info)

    #Send a notification
    print(f"Welcome email sent to {email}")

    return True

# ---
def validate_user_data(name, email, age):
    """Validate user input data""" #Says what function is doing inside triple quotes
    if not name:
        return False, "Name is required"
    if not email or "@" not in email:
        return False, "Valid email is required"
    if age < 0 or age > 120:
        return False, "Age must be between 0-120"
    return True, "Valid"

def format_user_data(name, email):
    """Format user data consistently"""
    return name.lower(), email.lower()

def save_user(user_list, name, email, age):
    """Save user to this list storage"""
    try:
        #Used in saving things to database
        user_info = f"{name}, {email}, {age}"
        user_list.append(user_info)
        return True, "User saved successfully"
    except Exception as e:
        return False, f"Error saving user: {e}"
    
def process_user_well(user_list, name, email, age):
    """Process new user with proper Error Handling"""
    #Step 1 - validate
    is_valid, message = validate_user_data(name, email, age)
    if not is_valid:
        return False, message
    #Step 2 - format
    formatted_name, formatted_email = format_user_data(name, email)
    #Step 3 - save to list
    success, save_message = save_user(user_list, formatted_name, formatted_email, age)
    if not success:
        return False, save_message
    
    print(user_list)

    return True, "User processed successfully"

is_processed, message = process_user_well([], "Alice", "email@email.com", 25)
print(message)