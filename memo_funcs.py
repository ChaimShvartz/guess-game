import json

high_path = 'guesses.txt'
users_path = 'users.txt'

def load_pre_high():
    try:
        with open(high_path) as f:
            return int(f.read().strip())
    except FileNotFoundError:
        return None


def update_high(new_high):
    try:
        with open(high_path, 'w') as f:
            f.write(str(new_high))
    except Exception as e:
        print(e)


def load_users():
    try:
        with open(users_path) as f:
            return [line.strip() for line in f.readlines()]
    except Exception as e:
        print(e)