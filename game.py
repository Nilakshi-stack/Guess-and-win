import random

def guess():
    
    user_number = int(input("enter number from (1,9): "))
    computer_number = random.randint(1,9)

    print(f"your number: {user_number}")
    print(f"computer number: {computer_number}")

    if computer_number == user_number:
        print("woww!!! you have guessed the number ")
    elif user_number <computer_number:
        print("Too low! ")
        print("try again.......")
    else:
        print("Too high")
        print("try again........")

