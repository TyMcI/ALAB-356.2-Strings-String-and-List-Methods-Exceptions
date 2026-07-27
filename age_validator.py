#
#. Task 3: Custom Exception Test (Age Validator)
#
# 1. Write a function validate_age(age) that:
#    Accepts a parameter age.
#    Raises a ValueError with an appropriate message if the age is not between 0 and 120 (inclusive).
# 2. Write a short script (e.g., age_validator.py) that:
#    - Prompts the user to enter their age.
#    - Calls validate_age with the input value.
#    - Uses try/except to catch the exception if the age is invalid, printing the error message.
#    - If no exception is raised, prints a message indicating that the age is accepted.
#
#

def VALIDATE_age(age):

# calculate if user can center bar and drink
    if (age < 0 or age > 120):
        raise ValueError("   VALIDATE_age: INVALID age was entered. Your Age= ", age) 
    else:
        return True
 

       
VALID_Selection = False     # Assume End_user will enter an incorrect selection
    
while not VALID_Selection:

    try:
        age = (int(input(" Please enter an age between 0 and 120 (inclusive): ")))
        VALIDATE_age(age)
        print("\nVALID age was entered. Your Age= ", age)
        break
    except ValueError:
        print("  Invalid age was entered. Your Age= ", age)

    except Exception as e:
        # Catches all exceptions except SystemExit, KeyboardInterrupt, GeneratorExit
        print(f"   An error occurred: {e}")
        print()

print()
