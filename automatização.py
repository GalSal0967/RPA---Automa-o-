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
    pyautogui.write('https://www.roblox.com/games/17687504411/2X-UPD-All-Star-Tower-Defense-X')
    pyautogui.press('enter')
    time.sleep(15)
    pyautogui.click(1290, 436)
    time.sleep(30)
    pyautogui.click(184, 377)
    pyautogui.click(184, 377)


keyboard.add_hotkey('f8', tarefa)
keyboard.wait('esc')