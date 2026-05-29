# 🤖 QA Automation Suite

> Projeto de automação de testes cobrindo **API REST** (Petstore) e **Web E2E** (SauceDemo), com relatórios Allure e pipelines CI via GitHub Actions.

[![API Tests](https://github.com/SEU_USUARIO/SEU_REPO/actions/workflows/api-tests.yml/badge.svg)](https://github.com/SEU_USUARIO/SEU_REPO/actions/workflows/api-tests.yml)
[![Web Tests](https://github.com/SEU_USUARIO/SEU_REPO/actions/workflows/web-tests.yml/badge.svg)](https://github.com/SEU_USUARIO/SEU_REPO/actions/workflows/web-tests.yml)

---

## 📁 Estrutura do Repositório

```
qa-automation/
├── api-tests/                  # Automação de API – Petstore
│   ├── tests/
│   │   ├── test_pet.py         # CRUD completo de Pet
│   │   ├── test_store.py       # Inventory e Orders
│   │   └── test_user.py        # Usuários e autenticação
│   ├── utils/
│   │   ├── api_client.py       # Cliente HTTP reutilizável
│   │   └── data_factory.py     # Geração de dados únicos por teste
│   ├── conftest.py
│   ├── pytest.ini
│   └── requirements.txt
│
├── web-tests/                  # Automação Web – SauceDemo
│   ├── pages/                  # Page Object Model
│   │   ├── base_page.py        # Classe base com métodos genéricos
│   │   ├── login_page.py
│   │   ├── inventory_page.py
│   │   ├── cart_page.py
│   │   └── checkout_page.py
│   ├── tests/
│   │   └── test_saucedemo.py   # Cenários E2E completos
│   ├── conftest.py             # Driver fixture + screenshot em falhas
│   ├── pytest.ini
│   └── requirements.txt
│
└── .github/
    └── workflows/
        ├── api-tests.yml       # Pipeline CI para API
        └── web-tests.yml       # Pipeline CI para Web
```

---

## 🧰 Tecnologias Utilizadas

| Camada        | Tecnologia                   | Versão  |
|---------------|------------------------------|---------|
| Linguagem     | Python                       | 3.11    |
| Framework     | Pytest                       | 8.2.0   |
| API Testing   | Requests                     | 2.31.0  |
| Web Testing   | Selenium WebDriver           | 4.21.0  |
| Relatórios    | Allure Report                | 2.13.5  |
| CI/CD         | GitHub Actions               | —       |

---

## ⚙️ Instalação e Execução Local

### Pré-requisitos

- Python 3.11+
- Google Chrome instalado
- Java 8+ (para geração do relatório Allure)
- [Allure CLI](https://docs.qameta.io/allure/#_installing_a_commandline) instalado

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/SEU_REPO.git
cd qa-automation
```

### 2. Testes de API

```bash
cd api-tests
pip install -r requirements.txt

# Executar todos os testes
pytest

# Com relatório Allure
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

### 3. Testes Web

```bash
cd web-tests
pip install -r requirements.txt

# Modo padrão (com janela do browser)
pytest

# Modo headless (sem interface gráfica)
pytest --headless

# Com relatório Allure
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

---

## 🧪 Cobertura de Testes

### API – Petstore (`/v2`)

| Endpoint                        | Método   | Cenário                                  |
|---------------------------------|----------|------------------------------------------|
| `/pet`                          | POST     | Criar pet · Payload inválido             |
| `/pet/{id}`                     | GET      | Buscar por ID · ID inexistente (404)     |
| `/pet/findByStatus`             | GET      | Filtrar por available / pending / sold   |
| `/pet`                          | PUT      | Atualizar pet completo                   |
| `/pet/{id}`                     | POST     | Atualizar via form data                  |
| `/pet/{id}`                     | DELETE   | Deletar · ID inexistente (404)           |
| `/pet/{id}/uploadFile`          | POST     | Upload de imagem                         |
| `/store/inventory`              | GET      | Inventário da loja                       |
| `/store/order`                  | POST     | Criar pedido · ID inválido               |
| `/store/order/{id}`             | GET      | Buscar · 404                             |
| `/store/order/{id}`             | DELETE   | Deletar pedido                           |
| `/user`                         | POST     | Criar usuário                            |
| `/user/createWithArray`         | POST     | Criar múltiplos (array)                  |
| `/user/createWithList`          | POST     | Criar múltiplos (list)                   |
| `/user/{username}`              | GET      | Buscar · 404                             |
| `/user/login`                   | GET      | Login válido · Inválido                  |
| `/user/logout`                  | GET      | Logout                                   |
| `/user/{username}`              | PUT      | Atualizar dados                          |
| `/user/{username}`              | DELETE   | Deletar · Verificar remoção              |

### Web – SauceDemo

| Cenário                                              | Tipo         |
|------------------------------------------------------|--------------|
| Login → Adicionar 2 produtos → Checkout → Confirmação| E2E completo |
| Login com usuário bloqueado                          | Negativo     |
| Login com credenciais inválidas                      | Negativo     |
| Adicionar produto e verificar badge do carrinho      | Funcional    |
| Checkout sem preencher campos obrigatórios           | Validação    |
| Ordenação de produtos por preço (menor → maior)      | Funcional    |

---

## 🏗️ Design Patterns Aplicados

### Page Object Model (POM)
Cada tela do SauceDemo possui uma classe própria em `pages/`. Isso separa completamente a lógica de navegação dos testes, facilitando manutenção: se o seletor de um botão mudar, apenas a Page Object é alterada.

```python
# Teste limpo — sem seletores CSS/XPath expostos
LoginPage(driver).open().login("standard_user", "secret_sauce")
```

### Factory Pattern
A `data_factory.py` gera dados únicos por execução usando timestamp, evitando conflitos entre testes paralelos ou execuções consecutivas.

```python
pet = PetFactory.create()   # id e name únicos a cada chamada
```

### Wrapper / Facade (APIClient)
O `APIClient` encapsula o `requests.Session`, adicionando logging automático via Allure em cada requisição, sem poluir o código dos testes.

---

## 🔄 Pipeline CI (GitHub Actions)

As pipelines são disparadas automaticamente em:
- **Push** em qualquer arquivo de `api-tests/` ou `web-tests/`
- **Pull Request** para a branch principal
- **Manualmente** via `workflow_dispatch`

Após cada execução, o relatório Allure é publicado como artefato e fica disponível por 7 dias na aba **Actions** do repositório.

```
Push → Checkout → Setup Python → Install deps → Run tests → Allure Report → Upload artifact
```

---

## 📸 Screenshots

> Adicione aqui prints do relatório Allure e das pipelines em execução após rodar o projeto.

---

## 👤 Autor

Desenvolvido por **Elias** · Disciplina de Qualidade de Software
