from playwright.sync_api import sync_playwright
import time

with sync_playwright() as pw:
    browser = pw.chromium.launch() # o (headless=False) faz o navegador abrir visivelmente, pq sem isso ele roda em background
    page = browser.new_page()
    page.goto('https://store.steampowered.com/app/2928600/Demon_Slayer_Kimetsu_no_Yaiba_The_Hinokami_Chronicles_2') #navega pra uma pagina
    

    preco = page.query_selector('.game_purchase_price')


    preco_real = preco.inner_text() #pega o texto do elemento
    print(preco_real) #imprime o preco



    preco_real = preco_real.replace('R$ ', '').replace(',', '.') #remove o R$ e a virgula do preco
    preco_real = float(preco_real) 
    print(preco_real) 


    

    #time.sleep(15) 
    browser.close()