import keyboard
import pyautogui
import time

def espera():
    time.sleep(0.5)

def tarefa():
    espera()
    pyautogui.press('win')
    espera()
    pyautogui.write("bakkesMod")
    espera()
    pyautogui.press('enter')
    time.sleep(2)
    pyautogui.press("win")
    espera()
    pyautogui.write("Epic Games")
    espera()
    pyautogui.press('enter')
    time.sleep(10)
    pyautogui.click(129, 235)
    espera()
    pyautogui.click(1484, 522)

keyboard.add_hotkey('f8', tarefa)
keyboard.wait('esc')