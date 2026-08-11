import webbrowser, time, pyautogui

with open("subset_M2T1NXSLV_5.12.4_20250813_064012_.txt","r") as file:
    data = file.read()

dd = data.split('\n')
print((len)(dd))

for i in dd:
    webbrowser.open(i)
    time.sleep(10)
    # pyautogui.hotkey('command', 'w')
    # print("tab closed")
    # time.sleep(2)