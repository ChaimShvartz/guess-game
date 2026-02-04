from random import randint
from memo_funcs import *

class UserNotFound(Exception):
    pass

def check_guess(secret_num, guess):
    if not (0 <= guess < 500):
        raise ValueError
    if guess == secret_num:
        print("Equal")
        return True
    print("Too low" if guess < secret_num else "Too high")
    return False

def is_user(users_list):
    user_name = input("Enter user name: ")
    password = input("Enter password: ")
    return f"{user_name}:{password}" in users_list

def loop_game():
    secret_num = randint(0, 500)
    count = 1
    pre_high = load_pre_high()
    if pre_high:
        print("Winner high -", pre_high)
    print(secret_num)
    while True:
        try:
            if check_guess(secret_num, int(input("Enter your guess(0 - 500): "))):
                break
            count += 1
        except ValueError:
            print("Invalid input, try again.")

    print(f"You success on {count} times")
    if not pre_high or count < pre_high:
        update_high(count)
        print("New high saved")


def main():
    users = load_users()
    while True:
        if not is_user(users):
            print("Yoy are not welcome!!!\nTry again")
            continue
        while True:
            if input("Press quit to exit, else press Enter: ") == 'quit':
                break
            loop_game()
        break

if __name__ == '__main__':
    main()