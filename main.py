from random import randint
from memo_funcs import *

class UserNotFound(Exception):
    pass

def check_guess(secret_num, guess):
    guess = int(guess)
    if not (0 <= guess < 500):
        raise ValueError
    if guess == secret_num:
        print("Equal")
        return True
    print("Too low" if guess < secret_num else "Too high")
    return False

def is_user():
    user_name = input("Enter user name: ")
    password = input("Enter password: ")
    return f"{user_name}:{password}" in load_users()

def main():
    if not is_user():
        exit("Yoy are not welcome!!!")
    secret_num = randint(0, 500)
    count = 1
    pre_high = load_pre_high()
    if pre_high:
        print("Winner high -", pre_high)

    while True:
        try:
            if check_guess(secret_num, input("Enter your guess(0 - 499): ")):
                break
            count += 1
        except ValueError:
            print("Invalid input, try again.")

    print(f"You success on {count} times")
    if not pre_high or count < pre_high:
        update_high(count)
        print("New high saved")


if __name__ == '__main__':
    print(load_users())
    main()