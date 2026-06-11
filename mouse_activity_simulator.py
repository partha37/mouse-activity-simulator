import pyautogui
import time
import sys
import ctypes
from datetime import datetime

pyautogui.FAILSAFE = False
numMin = 3
inc = 0

if ((len(sys.argv) < 2) or sys.argv[1].isalpha() or int(sys.argv[1]) < 1):
    loopenable = False
    maxip = 5  # default value for reference not used
else:
    maxip = int(sys.argv[1])  # assigned val from sys.argv
    loopenable = True

while(True):
    x = 0
    if (inc >= maxip and loopenable == True):
        ctypes.windll.user32.LockWorkStation()
        exit()
    while(x < numMin):
        time.sleep(60)
        x += 1
    for i in range(0, 3):
        pyautogui.press("shift")
    print("Movement made at {}".format(datetime.now().time()))
    inc += 1  # increment
