import keyboard
import time
import pyautogui 

def espera():
    time.sleep(0.5)


def tarefa():
    espera()
    pyautogui.press('win')
    espera()
    pyautogui.write("Explorador de Arquivos")
    espera()
    pyautogui.press('enter')
    time.sleep(2)
    pyautogui.hotkey('ctrl', 'l')
    espera()
    pyautogui.write("C:\\Users\\Gabriel\\Python - RPA")
    espera()


keyboard.add_hotkey('f8', tarefa)
keyboard.wait('esc')
