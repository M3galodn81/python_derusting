def validate_num_input(user_input):
    try:
        user_input = float(user_input)
        return True
    except:
        return False

def get_number(prompt,isDivision = False):
    while True:
        user_input = input(prompt)
        if validate_num_input(user_input):
            if (isDivision) and float(user_input) == 0: 
                print("Zero is invalid")
                continue
            return float(user_input)
        else:
            print("Please enter a valid number")

def get_two_numbers(operation):
    first_num = get_number("Enter the first number: ")
    second_num = get_number("Enter the second number: ",True if operation == 4 else False)
    return first_num,second_num


def main():
    print("Welcome to Basic Calculator")
    while True:
        print("Select an operation")    
        print("1) Addition")    
        print("2) Subtraction")    
        print("3) Multiplication")
        print("4) Division")

        try:
            user_option = int(input("> "))
            if user_option > 4 or user_option < 1:
                raise ValueError
            break
        except:
            print("!!!   Please enter a valid number   !!!")
            continue

    nums = get_two_numbers(user_option)
    first_num , second_num = nums[0],nums[1]
    answer_string = "The answer is "

    match user_option:
        case 1:
            print(f"{answer_string} {first_num + second_num}")
    
        case 2:
            print(f"{answer_string} {first_num - second_num}")
            
        case 3:
            print(f"{answer_string} {first_num * second_num}")
            
        case 4:
            print(f"{answer_string} {first_num / second_num}")

    
            
    
    print("Thank you for using the calculator")



if __name__ == "__main__":
    main()