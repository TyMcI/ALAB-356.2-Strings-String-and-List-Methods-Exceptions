#
#
# Task 2: List Management with Error Handling
# 1. Write a Python script (e.g., list_manager.py) that manages a list of integers using 
#        a text-based menu. The menu should offer the following options:
#    (a) Add a number: Prompt the user for an integer and append it to the list.
#    (b) Remove a number: Prompt for an index and attempt to remove the element at that index using list.pop(index).
#    (c) Display the list: Print the current list of numbers.
#    (d) Quit: Exit the program.
#
# 2. Use a loop to continuously display the menu until the user chooses to quit.
#
# 3. Implement error handling using try/except:
#   - Catch errors when a non-integer is entered for the number or index.
#   - Catch an IndexError if the user provides an invalid index for removal.
#
# 4. Display clear error messages for any exceptions without terminating the program abruptly.
#

LIST_of_intergers = [56,87,43,77,12,15]


def ADD_number(LIST_of_intergers):
    VALID_Selection = False     # Assume End_user will enter an incorrect selection

    while not VALID_Selection:
       
        try:
            TMP_int = (int(input("Enter an interger to ADD to the list: "))) 
            LIST_of_intergers.append(TMP_int)
            VALID_Selection = True

        except ValueError:
            print("  ADD_number: Invalid non numeric selection, Please enter an interger ")
                              
        except Exception as e:
            # Catches all exceptions except SystemExit, KeyboardInterrupt, GeneratorExit
            print(f"  ADD_number: An error occurred: {e}")
           

                
def REMOVE_number(LIST_of_intergers):
    VALID_Selection = False     # Assume End_user will enter an incorrect selection
    
    while not VALID_Selection:
        
        try:
            index = (int(input("Enter index of number to REMOVE to the list: "))) 
            LIST_of_intergers.pop(index)
            VALID_Selection = True

            print("[",LIST_of_intergers[index], "] at index", index, "was removed")
        except IndexError:
            print("   INVALID index: , Enter a valid index number ")

        except Exception as e:
            # Catches all exceptions except SystemExit, KeyboardInterrupt, GeneratorExit
            print(f"  REMOVE_number: An error occurred: {e}")


def DISPLAY_list (LIST_of_intergers):
    print(LIST_of_intergers)


def USR_menu():
    MENU_selection = 0
    CONT_display_Menu = True
    VALID_Selection = False     # Assume End_user will enter an incorrect selection
#
    while CONT_display_Menu:

        print(
        """
        +================================+
        | LIST MANAGER
        |
        | 1. Add a number
        | 2. Remove a number
        | 3. Display the list: 
        | 4. Quit
        |
        | Enter your choice (1-4):
        +================================+
        """)
    #
    # Verify that valid menu Selection was entered
    #
        while not VALID_Selection:
            
            try:
                MENU_selection = (int(input("Enter your choice (1-4): ")))  
                #
            # Run function associated with the end user's choice
            #
                if MENU_selection == 1:
                    ADD_number(LIST_of_intergers)
                    break   # The break after these success function call, cause the menu to be redisplayed
                elif MENU_selection == 2:
                    REMOVE_number(LIST_of_intergers)
                    break

                elif  MENU_selection == 3:
                    DISPLAY_list (LIST_of_intergers)
                    break
                elif  MENU_selection == 4:
                    print("   Thank you for using our list")
                    CONT_display_Menu = False
                    break
                else:
                    print("    [", MENU_selection, "]Invalid menu selection, Enter a number between [1-4]>")
                   
            except ValueError:
                print("   USR_menu: Invalid non numeric selection, Enter an interger between [1-4] ")
                        
#
#
# Main Body
#
USR_menu()
