print("_____________________________________________\n\n\t\tWELCOME!")

while True:
    print("\nINPUT THE TOPIC YOU'D LIKE TO LEARN IN PYTHON\n_____________________________________________")
    print("Print Statements")
    print("Variables")
    print("Operators")
    print("Conditionals")
    print("Loops")
    print("Lists")
    print("Functions")
    Topic_choice = input("Enter the topic you want to learn: ")
    print("_____________________________________________")

    if Topic_choice == "Print Statements":
        while True:
            print("_____________________________________________\n\nPrint Statements")
            print("\n1. Definition")
            print("2. Example")
            print("3. Back to Main Menu")
            print("_____________________________________________")
            sub_choice = input("Enter your choice: ")
            if sub_choice == "1":
                print("_____________________________________________\n\nPrint Statements")
                print("\t -are used to display output to the console.")
                print("\t -you can use the print() function to display text or output values.")
                continue
            elif sub_choice == "2":
                print("_____________________________________________\n")
                print("Example: print('Hello, World!')")
                user_text = input("Try it yourself! Type something to print: ")
                print(user_text)
                print(f"You printed: {user_text}")
                continue
            elif sub_choice == "3":
                break
            else:
                print("Invalid choice. Please try again.")
        
    elif Topic_choice == "Variables":
        while True:
            print("_____________________________________________\n\nVariables")
            print("\n1. Definition")
            print("2. Example")
            print("3. Back to Main Menu")
            print("_____________________________________________")
            print()
            sub_choice = input("Enter your choice: ")
            if sub_choice == "1":
                print("_____________________________________________\n\nVariables")
                print("\t -are used to store data values.")
                print("\t -you can assign a value to a variable using the '=' operator.")
                continue
            elif sub_choice == "2":
                print("_____________________________________________\n")
                print("Example: x = 5")
                user_variable = input("Try it yourself! Type a variable name and value (e.g., x = 10): ")
                print(user_variable)
                print(f"You created a variable: {user_variable}")
                continue
            elif sub_choice == "3":
                break
            else:
                print("Invalid choice. Please try again.")

    elif Topic_choice == "Operators":
        while True:
            print("1. Arithmetic Operators")
            print("2. Comparison Operators")
            print("3. Logical Operators")
            print("4. Back to Main Menu")
            print("_____________________________________________")
            operator_choice = input("Enter the type of operator you want to learn about: ")
            if operator_choice == "1":
                print("_____________________________________________\n\nArithmetic Operators")
                print("\t -are used to perform mathematical operations.")
                print("\t -you can use operators like +, -, *, /, %, ** to perform calculations.")
                print("Example: print(5 + 3)\n_____________________________________________")
                user_operator = input("Try it yourself! Type an arithmetic expression (e.g., 5 + 3): ")
                print("Outcome:", eval(user_operator))
                print("_____________________________________________")
                continue
            if operator_choice == "2":
                print("_____________________________________________\n\nComparison Operators")
                print("\t -are used to compare values.")
                print("\t -you can use operators like ==, !=, >, <, >=, <= to compare values.")
                print("Example: print(5 > 3)\n_____________________________________________")
                user_operator = input("Try it yourself! Type a comparison expression (e.g., 5 > 3): ")
                print("Outcome:", eval(user_operator))
                print("_____________________________________________")
                continue
            if operator_choice == "3":
                print("_____________________________________________\n\nLogical Operators")
                print("\t -are used to combine conditional statements.")
                print("\t -you can use operators like and, or, not to combine conditions.")
                print("Example: print(5 > 3 and 5 < 10)")
                print("Outcome: True\n_____________________________________________")
                user_operator = input("Try it yourself! Type a logical expression (e.g., 5 > 3 and 5 < 10): ")
                print("Outcome:", eval(user_operator))
                print("_____________________________________________")
                continue
            if operator_choice == "4":
                break
            else:
                print("Invalid choice. Please try again.")

    elif Topic_choice == "Conditionals":
        while True:
            print()
            print("_____________________________________________\n\nConditionals")
            print("\n1. Definition")
            print("2. Example")
            print("3. Back to Main Menu")
            print("_____________________________________________")
            print()
            sub_choice = input("Enter your choice: ")
            if sub_choice == "1":
                print("_____________________________________________\n\nConditionals")
                print("\t -are used to make decisions in your code.")
                print("\t -you can use if, elif, and else statements to control the flow of your program.")
            elif sub_choice == "2":
                print("_____________________________________________\n")
                print("Example: if x > 5:\n\tprint('x is greater than 5')\nOutcome: x is greater than 5")
                user_conditional = input("\nTry it yourself! Type a number for x: ")
                try:
                                    x = float(user_conditional)
                                    if x > 5:
                                        outcome = "x is greater than 5"
                                    elif x == 5:
                                        outcome = "x is equal to 5"
                                    else:
                                        outcome = "x is less than 5"
                                    print("Outcome:", outcome)
                
                                    print("You tested x =", user_conditional)
                                    print("Thats it!")
                                    print("Now you only edited the value of x and the program will tell you if x is greater than, equal to, or less than 5.")
                                    print("In your own conditional statements, you can edit any part of the statement as long as you follow the correct syntax. Although i only allowed you to edit the value of x it doesn't mean you can't create/modify other parts of the statement.")
                
                except ValueError:
                                    print("Outcome: Please enter a valid number.")
            elif sub_choice == "3":
                break
            else:
                print("Invalid choice. Please try again.")


    elif Topic_choice == "Loops":
        while True:
            print()
            print("_____________________________________________\n\nLoops")
            print("\n1. Definition")
            print("2. Example")
            print("3. Back to Main Menu")
            print("_____________________________________________")
            print()
            sub_choice = input("Enter your choice: ")
            if sub_choice == "1":
                print("_____________________________________________\n\nLoops")
                print("\t -are used to repeat a block of code multiple times.")
                print("\t -you can use for loops or while loops to iterate over a sequence or condition.")
            elif sub_choice == "2":
                print("Example: for i in range(5):\n\tprint(i)\nOutcome: \n0 \n1 \n2 \n3 \n4\n_____________________________________________")
                user_loop = input("Try it yourself! Type a number for the range (e.g., 5): ")
                try:
                    loop_range = int(user_loop)
                    print("Outcome:")
                    for i in range(loop_range):
                        print(i)
                except ValueError:
                    print("Outcome: Please enter a valid integer.")
            elif sub_choice == "3":
                break
            else:
                print("Invalid choice. Please try again.")

    elif Topic_choice == "Lists":
        while True:
            print()
            print("_____________________________________________\n\nLists")
            print("\n1. Definition")
            print("2. Example")
            print("3. Back to Main Menu")
            print("_____________________________________________")
            print()
            sub_choice = input("Enter your choice: ")
            if sub_choice == "1":
                print("__________________________________________________________________________________\n\nLists")
                print("\t -are used to store multiple items in a single variable.")
                print("\t -you can create a list using square brackets [] and separate items with commas.")
            elif sub_choice == "2":
                 print("_____________________________________________\n")
                 print("Example: my_list = [1, 2, 3, 4, 5]\nOutcome: [1, 2, 3, 4, 5]")
                 user_list = input("Try it yourself! Type a list of items separated by commas (e.g., apple, banana, cherry): ")
                 my_list = [item.strip() for item in user_list.split(',')]
                 print("Outcome:", my_list)
                 print("You created a list:", my_list)
            elif sub_choice == "3":
                break
            else:
                print("Invalid choice. Please try again.")

    elif Topic_choice == "Functions":
        while True:
            print()
            print("_____________________________________________\n\nFunctions")
            print("\n1. Definition")
            print("2. Example")
            print("3. Back to Main Menu")
            print("_____________________________________________")
            print()
            sub_choice = input("Enter your choice: ")
            if sub_choice == "1":
                 print("_____________________________________________\n\nFunctions")
                 print("\t -are used to group a set of statements together to perform a specific task.")
                 print("\t -you can define a function using the 'def' keyword and call it by its name.")
            elif sub_choice == "2":
                 print("_____________________________________________\n")
                 print("Example: \ndef greet():\n\tprint('Hello!')\ngreet()\nOutcome: Hello!")
                 user_function = input("Try it yourself! Type a simple function definition (e.g., def greet(): print('Hi')): ")
                 exec(user_function)
                 function_name = user_function.split('(')[0].split()[1]
                 eval(f"{function_name}()")
                 print("You defined and called the function:", function_name)
            elif sub_choice == "3":
                break
    else:
        print("_____________________________________________\n\nTopic not recognized.")

    another_topic = input("_____________________________________________\n\nWould you like to learn another topic? (Yes/No) ").strip().lower()
    if another_topic in ("yes", "y"):
        continue
    elif another_topic in ("no", "n"):
        break
    else:
        print("Please enter Yes or No.")
        continue

print("_____________________________________________\n\nThank you for using my program !")
