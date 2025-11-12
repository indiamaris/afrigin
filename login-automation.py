#!/usr/bin/env python3
"""
Script de automação de login para ambiente Dev ou QA
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

# Credenciais
CREDENTIALS = {
    "email": "AfxTradeImpactLoungeAPIAdmin@one-beyond.com",
    "password": "Password!23"
}

# URLs
URLS = {
    "dev": "http://localhost:5173/login",
    "qa": "https://dev.afx.onebeyond.cloud/login"
}


def setup_chrome_driver():
    """Configura e retorna o driver do Chrome"""
    chrome_options = Options()
    # Opções úteis para desenvolvimento
    # chrome_options.add_argument("--headless")  # Descomente para modo headless
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    # Mantém o Chrome aberto mesmo após o script terminar
    chrome_options.add_experimental_option("detach", True)
    
    try:
        driver = webdriver.Chrome(options=chrome_options)
        return driver
    except Exception as e:
        print(f"Erro ao iniciar o Chrome: {e}")
        print("Certifique-se de que o ChromeDriver está instalado e no PATH.")
        raise


def login(driver, url):
    """Realiza o login no site"""
    print(f"\nNavegando para: {url}")
    driver.get(url)
    
    # Aguarda a página carregar
    time.sleep(2)
    
    try:
        # Aguarda os campos de input estarem disponíveis
        wait = WebDriverWait(driver, 10)
        
        # Localiza o campo de email
        # Tentando diferentes seletores baseados no HTML fornecido
        email_selectors = [
            (By.NAME, "email"),
            (By.ID, "email"),
            (By.CSS_SELECTOR, "input[name='email']"),
            (By.CSS_SELECTOR, "input[type='text'][name='email']")
        ]
        
        email_field = None
        for selector_type, selector_value in email_selectors:
            try:
                email_field = wait.until(
                    EC.presence_of_element_located((selector_type, selector_value))
                )
                break
            except:
                continue
        
        if not email_field:
            raise Exception("Campo de email não encontrado")
        
        # Localiza o campo de senha
        password_selectors = [
            (By.NAME, "password"),
            (By.ID, "password"),
            (By.CSS_SELECTOR, "input[name='password']"),
            (By.CSS_SELECTOR, "input[type='password'][name='password']")
        ]
        
        password_field = None
        for selector_type, selector_value in password_selectors:
            try:
                password_field = driver.find_element(selector_type, selector_value)
                break
            except:
                continue
        
        if not password_field:
            raise Exception("Campo de senha não encontrado")
        
        # Preenche os campos
        print("Preenchendo credenciais...")
        email_field.clear()
        email_field.send_keys(CREDENTIALS["email"])
        time.sleep(0.5)
        
        password_field.clear()
        password_field.send_keys(CREDENTIALS["password"])
        time.sleep(0.5)
        
        # Localiza e clica no botão de login
        login_button_selectors = [
            (By.CSS_SELECTOR, "button[type='submit']"),
            (By.XPATH, "//button[contains(text(), 'Sign In')]"),
            (By.CSS_SELECTOR, "button._button_xn358_86"),
            (By.XPATH, "//button[.//text()='Sign In']")
        ]
        
        login_button = None
        for selector_type, selector_value in login_button_selectors:
            try:
                login_button = driver.find_element(selector_type, selector_value)
                break
            except:
                continue
        
        if not login_button:
            raise Exception("Botão de login não encontrado")
        
        print("Clicando no botão de login...")
        login_button.click()
        
        # Aguarda um pouco para verificar se o login foi bem-sucedido
        time.sleep(3)
        
        # Verifica se houve redirecionamento ou mudança na URL
        current_url = driver.current_url
        if "login" not in current_url.lower():
            print("✓ Login realizado com sucesso!")
            print(f"Redirecionado para: {current_url}")
            return True
        else:
            # Verifica se há mensagens de erro visíveis
            try:
                error_elements = driver.find_elements(By.CSS_SELECTOR, "[class*='error'], [class*='Error']")
                if error_elements:
                    print("⚠ Possível erro no login. Verifique as credenciais.")
                else:
                    print("✓ Login processado. Verificando...")
                    time.sleep(2)
                    return True
            except:
                print("✓ Login processado.")
                return True
                
    except Exception as e:
        print(f"Erro durante o login: {e}")
        return False


def main():
    """Função principal"""
    try:
        # Usa sempre o ambiente dev
        environment = "dev"
        url = URLS[environment]
        
        # Configura o driver
        print("\nAbrindo o Chrome...")
        driver = setup_chrome_driver()
        
        # Realiza o login
        success = login(driver, url)
        
        if success:
            print("\n✓ Processo concluído com sucesso!")
            print("O navegador permanecerá aberto.")
        else:
            print("\n✗ Falha no processo de login.")
            print("O navegador permanecerá aberto para verificação.")
        
        # Mantém o script em execução para evitar que o Chrome feche
        print("\nPressione Ctrl+C para encerrar o script (o Chrome permanecerá aberto).")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\nScript encerrado. O navegador permanecerá aberto.")
            
    except KeyboardInterrupt:
        print("\n\nProcesso interrompido pelo usuário.")
        print("O navegador permanecerá aberto.")
    except Exception as e:
        print(f"\nErro: {e}")
        print("O navegador permanecerá aberto.")
        # Mantém o script em execução mesmo em caso de erro
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\nScript encerrado. O navegador permanecerá aberto.")


if __name__ == "__main__":
    main()

