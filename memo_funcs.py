import json

high_path = 'guesses.txt'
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
