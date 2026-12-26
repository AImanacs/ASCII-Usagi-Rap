# So, this script should empty the screen and play the section of the Usagi rap, with ASCII Usagi.
# It will take the prints and resize them to fit in a 1:1 pixel:character in the terminal being used
# It resizes dynamically, for each print, so the terminal can change sizes and printing will still work
# FPS is 10

# Animation has two parts: draw the ASCII, then move back the cursor and wait 0.1 seconds (since 10 FPS). Then draw the ASCII of the next image over it

from PIL import Image
import numpy as np
import os
import time
from just_playback import Playback
from pathlib import Path

HOME = os.path.expanduser('~')
UP = "\033[F"

os.chdir(Path(__file__).resolve().parent) #Ok this isn't the MOST robust but it'll be ok. Probably.

# Takes in a print, outputs the image resized to terminal dimensions
def terminify(img):
    cols, rows = os.get_terminal_size()
    imcols, imrows = img.size
    scaler = (min((cols/imcols), (rows/imrows))) 
    resized = img.resize((int(scaler*imcols),int(scaler*imrows/2))) # Ok. This is the black magic part. So the characters are narrower than the newlines are tall. So by converting pixels to characters, we
                                                                    # naturally get a little stretch vertically. So we want our resized image to be a little squashed vertically in pixels, so when it is
                                                                    # converted to newlines it stretches out. So we do scale it, but we scale the rows down even further. I found that a factor of 1/2 worked
                                                                    # pretty well and so I kept that.
    return resized

# Takes an image. For each pixel in the image, if it corresponds to a totally black pixel, print " ". Otherwise, print the fill character.
def printout(img,fill='o'):
    printarr = np.asarray(img).max(axis=2)
    numrows, numcols = printarr.shape
    for row in range(numrows):
        for col in range(numcols):
            if printarr[row][col] == 0:
                print(" ",end="")
            else:
                print(fill,end="")
        print("\n")

# Takes in a print number, empties the terminal and moves the character to the start, draws the print on the terminal, moves back the cursor, waits "delay" seconds before returning (default 0.1)
def draw(index : int, delay=0.1):
    pth = "../prints/print" + str(index) + ".png"
    drawimg = terminify(Image.open(pth))
    cols, rows = os.get_terminal_size()
    clear_screen = UP*(rows+1) + (" "*cols + "\n")*rows + UP*(rows+1)
   
    print(clear_screen) # Now the screen is cleared

    printout(drawimg)

    time.sleep(delay)

    return True


def main():

    playback = Playback("../audio/usagi_rap_audio.mp3")
    playback.play()

    print('\033[?25l', end="") # Disables cursor blinking

    for i in range(50):
        draw(i)

    while playback.active:
        time.sleep(0.1)

    print('\033[?25h', end="")
    print("\n"*3) # Gives a little bit of space before next prompt



main()
