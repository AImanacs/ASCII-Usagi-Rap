from PIL import Image
from numpy import asarray
import numpy as np
import os

INITIAL_FRAMES = 11
BELL_FRAMES = 13

PRINT_NUM = 0

HOME = os.path.expanduser("~")

# Get prints of a specified index frame and its mirror image, where reflect_offset is the final index of the frames to be reflected
def process_prints(i : int, reflect_offset : int):
        global PRINT_NUM
        if PRINT_NUM == INITIAL_FRAMES:
            PRINT_NUM = 2*INITIAL_FRAMES
        elif PRINT_NUM == 2*INITIAL_FRAMES + BELL_FRAMES:
            PRINT_NUM = 2*INITIAL_FRAMES + 2*BELL_FRAMES
        path = HOME + "/Documents/usagi_rap/frames/original_frame" + str(i) + ".png"
        blackim = Image.open(path)
        barr = asarray(blackim)
        secpath = HOME + "/Documents/usagi_rap/frames/sub_frame" + str(i) + ".png"
        whiteim = Image.open(secpath)
        warr = asarray(whiteim)

        # Subtract the two arrays and whiten out the print
        savepath = HOME + "/Documents/usagi_rap/prints/print" + str(PRINT_NUM) + ".png"
        PRINT_NUM+=1 
        newarr = warr - barr 

        newarr[np.any(newarr != 0, axis=-1)] = 255

        finimg = Image.fromarray(newarr)
        finimg.save(savepath)

        if reflect_offset > 0:
            newfinimg = finimg.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            clonepath = HOME + "/Documents/usagi_rap/prints/print" + str(reflect_offset+PRINT_NUM-1) + ".png"
            newfinimg.save(clonepath)


# Get prints of periodic dance
for i in range(3,14):
    process_prints(i,INITIAL_FRAMES)

# Get prints of Usagi hitting the bell
for i in range(24,37):
    process_prints(i,BELL_FRAMES)

# Get prints of Usagi doing the dab
for i in range(54,56):
    process_prints(i,-1)

# TODO Crop prints to only contain Usagi
# prints 0-49, inclusive
for i in range(50):
    pth = HOME + "/Documents/usagi_rap/prints/print" + str(i) + ".png"
    imarr = np.asarray(Image.open(pth))
    arr = imarr.mean(axis=2) # Now every cell is 255 or 0
    
    # Compute max for every row. Take the indices which have the maximum value. The first one is the top of the image (trow) the last one is the bottom (brow)
    rows = np.max(arr,axis=1)
    white_row_indices = np.where(rows == rows.max())[0]
    trow, brow = white_row_indices[0], white_row_indices[-1]

    # Now for columns
    cols = np.max(arr,axis=0)
    white_col_indices = np.where(cols == cols.max())[0]
    lcol, rcol = white_col_indices[0], white_col_indices[-1]

    # Now crop the image between (lcol, trow) and (rcol, brow)
    imarr = imarr[trow:brow+1, lcol:rcol+1, :]
    im = Image.fromarray(imarr)
    im.save(pth)

