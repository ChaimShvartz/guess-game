from random import randint

secret_num = randint(0, 500)
count = 1
while True:
    guess = input("Enter your guess(0 - 499): ")
    try:
        guess = int(guess)
        if not 0 <= guess < 500:
            raise ValueError
    except ValueError:
        print("Invalid input, try again.")
    else:
        if guess == secret_num:
            print("Equal")
            break
        print("Too low" if guess < secret_num else "Too high")
        count += 1
print(f"You success on {count} times")