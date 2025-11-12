# Login Automation Script

Script Python para automação de login nos ambientes Dev e QA.

## Instalação

1. Instale as dependências:
```bash
pip3 install -r requirements.txt
```

2. Certifique-se de ter o ChromeDriver instalado:
   - Opção 1: Instalar via Homebrew (macOS):
     ```bash
     brew install chromedriver
     ```
   - Opção 2: Baixar manualmente de https://chromedriver.chromium.org/
   - Opção 3: O Selenium 4+ pode gerenciar o driver automaticamente se você tiver o Chrome instalado

## Uso

Execute o script de uma das seguintes formas:

**Opção 1 - Usando python3:**
```bash
python3 login-automation.py
```

**Opção 2 - Tornando o script executável (apenas uma vez):**
```bash
chmod +x login-automation.py
./login-automation.py
```

O script irá:
1. Solicitar que você escolha entre "dev" ou "qa"
2. Abrir o Chrome automaticamente
3. Navegar para a URL apropriada
4. Preencher as credenciais automaticamente
5. Clicar no botão de login
6. Aguardar confirmação antes de fechar

## Credenciais

As credenciais estão configuradas no script:
- Email: AfxTradeImpactLoungeAPIAdmin@one-beyond.com
- Password: Password!23

## Ambientes

- **Dev**: http://localhost:5173/login
- **QA**: https://dev.afx.onebeyond.cloud/login

# afrigin
