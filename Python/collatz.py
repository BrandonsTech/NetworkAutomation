def collatz(number):
    if number % 2 == 1:
        print(3 * number + 1)
        return 3 * number + 1
    else:
        print(number // 2)
        return number // 2

try:
    user_input = int(input("Enter a number:\n"))
    while user_input != 1:
        user_input = collatz(user_input)
except ValueError:
    print(f"Error: {ValueError}\n You must enter an integer.")