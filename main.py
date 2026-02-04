from random import randint
from memo_funcs import *
from datetime import datetime

def check_guess(secret_num, guess) -> bool:
    if not (0 <= guess < 500):
        raise ValueError
    if guess == secret_num:
        print("Equal")
        return True
    print("Too low" if guess < secret_num else "Too high")
    return False

def is_user(users_list) -> bool:
    user_name = input("Enter user name: ")
    password = input("Enter password: ")
    return f"{user_name}:{password}" in users_list

def init_data() -> tuple:
    status = load_status()
    if status and input("Do you want continue the previous game(Y / N): ") == 'Y':
        print(f"secret number -> {status['secret_number']}\nguesses count -> {status["guesses_count"]}")
        print(f"last guess -> {status["last_guess"]}\nlast answer -> {status["last_answer"]}")
        return status['secret_number'], status['guesses_count'], status['last_guess']
    return randint(0, 500), 1, None

def loop_game() -> bool:
    secret_num, count, guess = init_data()
    pre_high = load_pre_high()
    if pre_high:
        print("Winner high -", pre_high)
    print(secret_num)

    while True:
        try:
            pre_guess = guess
            guess = input("Enter your guess(0 - 500): ")
            if guess == "quit":
                return False
            if count > 1 and guess == 's':
                pre_answer = 'low' if pre_guess < secret_num else 'high'
                status = {'timestamp': datetime.now(), 'secret_number': secret_num, 'guesses_count': count, 'last_guess': pre_guess, 'last_answer': pre_answer}
                print("Your status saved" if save_status(status) else "Your status doesn't saved")
                return False
            guess = int(guess)
            if check_guess(secret_num, guess): # המשתמש הצליח
                break
            count += 1
        except ValueError:
            print("Invalid input, try again.")

    print(f"You success on {count} times")
    if not pre_high or count < pre_high:
        print("New high saved" if update_high(count) else "New high doesn't saved")
    return True

def main():
    users = load_users()
    while True:
        if not is_user(users):
            print("Yoy are not welcome!!!\nTry again")
            continue
        while True:
            if not loop_game():  # יצא באמצע המשחק
                return
            if input("Press quit to exit, else press Enter: ") == 'quit':
                return


if __name__ == '__main__':
    main()