import time

def Topics(text):
    for i in range(9):
        print("⚽" * i, end='')
        time.sleep(1)
    print('\n')
    print(text, flush=True)
    print('')
    for i in range(9):
        print("⚽" * i, end='')
        time.sleep(1)
    print()
