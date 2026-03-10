def count_digits_string():
    """Calculates the number of digits in a user-provided number."""
    user_input = input("Enter a number: ")
    
    if user_input.startswith('-'):
        number_string = user_input[1:]
    else:
        number_string = user_input

    if number_string.isdigit():
        num_digits = len(number_string)
        print(f"The number of digits in {user_input} is: {num_digits}")
    else:
        print("Invalid input. Please enter an integer.")
        
count_digits_string()
