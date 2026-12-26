# So, this script should empty the screen and play the section of the Usagi rap, with ASCII Usagi.
# It will take the prints and resize them to fit in a 1:1 pixel:character in the terminal being used
# It resizes dynamically, for each print, so the terminal can change sizes and printing will still work
# FPS is 10

# Animation has two parts: draw the ASCII, then move back the cursor and wait 0.1 seconds (since 10 FPS). Then draw the ASCII of the next image over it

from PIL import Image
import numpy as np
import os
import time

HOME = os.path.expanduser('~')
UP = "\033[F"

# Takes in a print, outputs the image resized to terminal dimensions
def terminify(img):
    cols, rows = os.get_terminal_size()
    imrows, imcols = img.size
    scaler = min((cols/imcols), (rows/imrows))
    resized = img.resize((int(scaler*cols),int(scaler*rows)))
    return resized

# Takes an image. For each pixel in the image, if it corresponds to a totally black pixel, print " ". Otherwise, print the fill character.
def printout(img,fill='#'):
    #TODO: Improve speed
    printarr = np.asarray(img).mean(axis=2)
    for row in range(printarr.shape[0]):
       for col in range(printarr.shape[1]):
            if printarr[row][col] == 0:
                print(" ",end="")
            else:
                print(fill,end="")
       print("\n")

# Takes in a print number, empties the terminal and moves the character to the start, draws the print on the terminal, moves back the cursor, waits "delay" seconds before returning (default 0.1)
def draw(index : int, delay=0.1):
    pth = HOME + "/Documents/usagi_rap/prints/print" + str(index) + ".png"
    drawimg = terminify(Image.open(pth))
    cols, rows = os.get_terminal_size()
    clear_screen = UP*(rows+1) + (" "*cols + "\n")*rows + UP*(rows+1)
   
    #TODO: delete after testing
    savepth = HOME + "/Documents/usagi_rap/prints/cache" + str(index) + ".png"
    drawimg.save(savepth)

    print(clear_screen) # Now the screen is cleared

    printout(drawimg)

    time.sleep(0.1)

    return True


def main():
    
    print('\033[?25l', end="") # Disables cursor blinking

    for i in range(50):
        draw(i)

    print('\033[?25h', end="")
    print("\n"*3) # Gives a little bit of space before next prompt



main()
