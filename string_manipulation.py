#
#
# Task 1: String Manipulation Challenge
# Write a Python script (e.g., string_manipulation.py) that:
# Prompts the user to enter a sentence.
# Converts the entire sentence to uppercase and prints the result.
# Prints the sentence in reverse order.
# Counts and displays the number of vowels (a, e, i, o, u, regardless of case) present in the sentence.
# Replaces every space in the sentence with a hyphen (-) and prints the modified string.
# Ensure that each output is clearly labeled (for example, “Uppercase:”, “Reversed:”, etc.).
#
#
def COUNT_vowels(INPUT_sentence):
   
    vowels = "aeiou"

    A_count=0
    E_count=0
    I_count=0
    O_count=0
    U_count=0

    for x in range(len(INPUT_sentence)):
        if INPUT_sentence[x].lower() in vowels:
            #print(INPUT_sentence[x], " :It's a vowel")
            if INPUT_sentence[x] == "a":
                A_count = A_count+1
            elif INPUT_sentence[x] == "e":
                E_count = E_count+1
            elif INPUT_sentence[x] == "i":
                I_count = I_count+1
            elif INPUT_sentence[x] == "o":
                O_count = O_count+1
            elif INPUT_sentence[x] == "u":
                U_count = U_count+1
            else:
                print("Something went wrong")
                break
                
    print("Number of \'a/A\' found", A_count)
    print("Number of \'e/E\' found", E_count)
    print("Number of \'i/I\' found", I_count)
    print("Number of \'o/O\' found", O_count)
    print("Number of \'u/U\' found", U_count)
    print("Total number of vowels:", A_count + E_count + I_count + O_count + U_count)
       

def REPLACE_space(INPUT_sentence):         
    REPLACED_sentence = INPUT_sentence.replace(" ", "-")
    return REPLACED_sentence

def REVERSE_order (INPUT_sentence):
    # use the slice [start:stop;setp] with a step of -1 to reverse
    
    REVERSED_sentence = INPUT_sentence[::-1]
    return REVERSED_sentence
   
#
# Main Body
#
print()
INPUT_sentence = input("Please enter a sentence: ")

print("\nUppercase:", INPUT_sentence.upper())

print("\nReversed:",REVERSE_order (INPUT_sentence))

print("\nHere is a count of the vowels in the string")
COUNT_vowels(INPUT_sentence)

#print("\nHere is the new sentence with the spaces replaced with a '-'")
print("\nReplaced:",REPLACE_space(INPUT_sentence))


print()