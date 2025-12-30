# Sistema de Gerenciamento de Componentes Eletrônicos

Aplicação web desenvolvida em **Django** para o gerenciamento de componentes eletrônicos, com controle de usuários, autenticação, dashboard interativo e alertas de estoque.

---

## Funcionalidades Principais

- Cadastro, edição e exclusão de componentes eletrônicos  
- Upload de imagens e datasheets (PDF ou imagem)  
- Dashboard com:
  - Itens mais pesquisados
  - Alertas de estoque
  - Exportação de dados em CSV
- Controle de usuários
- Controle de permissões de acesso
- Sistema de autenticação e recuperação de senha
- Interface responsiva utilizando **Bootstrap**

---

## Tecnologias Utilizadas

- Python 3.10+
- Django 5.2
- PostgreSQL
- Bootstrap 5
- Chart.js
- HTML5 / CSS3

---

## Estrutura do Projeto

```text
Case/
├── Case/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/
├── components/
├── templates/
├── static/
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

---

## Requisitos

- Python 3.10.11 ou superior  
- Pip  
- PostgreSQL  
- Ambiente virtual (`venv`)  

---

## Instalação e Configuração

### 1️ Criar o ambiente virtual

#### Linux / macOS
```bash
python3 -m venv venv
```

#### Windows
```cmd
python -m venv venv
```

---

### 2️ Ativar o ambiente virtual

#### Linux / macOS
```bash
source venv/bin/activate
```

#### Windows (Prompt de Comando)
```cmd
venv\Scripts\activate.bat
```

#### Windows (PowerShell)
```powershell
.\venv\Scripts\Activate.ps1
```

---

### 3 Instalar as dependências

```bash
pip install -r requirements.txt
```

---

## Configuração do Banco de Dados (PostgreSQL)

```sql
CREATE DATABASE componentes_db;
CREATE USER componentes_user WITH PASSWORD 'sua_senha';
GRANT ALL PRIVILEGES ON DATABASE componentes_db TO componentes_user;
```

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'componentes_db',
        'USER': 'componentes_user',
        'PASSWORD': 'sua_senha',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

## Migrações

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Criar Superusuário

```bash
python manage.py createsuperuser
```

---

## Executar o Servidor

```bash
python manage.py runserver
```

Acesse:
http://127.0.0.1:8000/

---

## Encerrar Ambiente Virtual

```bash
deactivate
```

---

## Licença

Projeto desenvolvido para fins didáticos.
