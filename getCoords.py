# import pyautogui
# import time

# print("Click anywhere on the screen to get the coordinates...")

# # Run this loop until a click is detected
# while True:
#     # Get the current mouse position
#     x, y = pyautogui.position()

#     print(x,y)

#     time.sleep(0.1)  # Add a small delay to avoid excessive CPU usage
# import osascript
# import config as cfg
# code,out,err = osascript.run(cfg.open_autodraw)

import pyautogui
import time
x = 250
y = 350
text = '7.599822246093079e33'
time.sleep(5)
pyautogui.click(x, y)  # Click to focus the text field
# Type the text
pyautogui.typewrite(text, interval=0.05) 