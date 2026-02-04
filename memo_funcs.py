import csv

high_path = 'guesses.txt'
users_path = 'users.txt'
status_path = 'status.csv'

def load_pre_high() -> int | None:
    try:
        with open(high_path) as f:
            return int(f.read().strip())
    except FileNotFoundError:
        return None

def update_high(new_high) -> bool:
    try:
        with open(high_path, 'w') as f:
            f.write(str(new_high))
            return True
    except Exception as e:
        print(e)
        return False

def load_users() -> list:
    try:
        with open(users_path) as f:
            return [line.strip() for line in f.readlines()]
    except Exception as e:
        print(e)
        return []

def save_status(status=None) -> bool:
    fieldnames = ['timestamp', 'secret_number', 'guesses_count', 'last_guess', 'last_answer']
    try:
        with open(status_path, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames)
            w.writeheader()
            if status:
                w.writerow(status)
            return True
    except Exception as e:
        print(e)
        return False

def load_status() -> dict | None:
    try:
        with open(status_path) as f:
            r = csv.DictReader(f)
            return next(r)
    except FileNotFoundError:
        return None

