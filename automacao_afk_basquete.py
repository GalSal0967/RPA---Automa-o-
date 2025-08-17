import pyautogui
import time
import keyboard

def tarefa ():
    time.sleep(1)
    pyautogui.press('win')
    pyautogui.write('Opera')
    time.sleep(1)
    pyautogui.press('enter')
    time.sleep(5)  # Espera o navegador abrir
    pyautogui.write('https://www.roblox.com/games/130739873848552/UPD-Basketball-Zero')
    pyautogui.press('enter')
    time.sleep(15)
    pyautogui.click(1290, 436)
    time.sleep(50)
    pyautogui.click(1534, 212)
    pyautogui.click(1534, 212)
    

keyboard.add_hotkey('f8', tarefa)
keyboard.wait('esc')