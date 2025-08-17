import keyboard
import time
import pyautogui as py

def espera():
    time.sleep(0.5)


def tarefa():
    espera()
    py.press('win')
    espera()
    py.write("GitBash")
    espera()
    py.press('enter')
    time.sleep(2)
    py.write("cd '/c/Users/Gabriel/Python - RPA'")
    espera()
    py.press('enter')
    espera()
    py.write("git add .")
    espera()
    py.press('enter')
    espera()
    py.write("git commit -m 'Automação de commit'")
    espera()
    py.press('enter')
    espera()
    py.write("git push origin main")
    espera()
    py.press('enter')
    espera()
    py.write("exit")
    espera()
    py.press('enter')


keyboard.add_hotkey('f8', tarefa)
keyboard.wait('esc')
