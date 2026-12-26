# Blank screen, print 1,2,3,4,5 in the top left, counting seconds

import time
import os


# Disable blinking cursor
print('\033[?25l', end="")

cols, rows = os.get_terminal_size()

up = "\033[F"
clearmsg = up*(rows+1) + (" "*cols + "\n")*rows + up*(rows+1)
print(clearmsg)

for i in range(6):
    msg = up*rows + "Hello there! We're making progress. Here is second " + str(i)
    print(msg)
    time.sleep(1)

print("\n"*3)

# Enable blinking cursor
print('\033[?25h', end="")
