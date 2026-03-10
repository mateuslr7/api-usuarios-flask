# API de Usuários - Flask

API REST para gerenciamento de usuários desenvolvida com **Flask**, utilizando **JWT para autenticação**, **SQLAlchemy para ORM** e arquitetura modular.

Projeto desenvolvido para estudo de **backend e APIs REST seguras**.

---

## Tecnologias

- Python
- Flask
- Flask-JWT-Extended
- Flask-SQLAlchemy
- MySQL
- bcrypt
- python-dotenv

---

## Estrutura do Projeto
api-usuarios
│
├── app.py
├── config.py
├── models.py
├── requirements.txt
│
├── auth
│ └── routes.py
│
├── usuarios
│ └── routes.py
│
├── services
│ └── usuario_service.py
│
├── decorators
│ └── admin_required.py

## Funcionalidades

- Cadastro de usuário
- Login com autenticação JWT
- Controle de acesso com roles
- CRUD completo de usuários
- Paginação de resultados
- Filtros por nome e email
- Arquitetura modular (Routes + Services)

## Configuração do ambiente

Crie um arquivo `.env` baseado no `.env.example`.

Exemplo:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=123456
DB_NAME=api_usuarios

JWT_SECRET_KEY=sua_chave_secreta

---

## Autenticação

A API utiliza **JWT (JSON Web Token)**.

Login:
POST /login

Retorna:
access_token


Esse token deve ser enviado no header das requisições:
Authorization: Bearer SEU_TOKEN


---

## Subir para o GitHub

Agora faça:

```bash
git add .
git commit -m "Adiciona .env.example para configuração do ambiente"
git push


---

## Exemplos de Endpoints

### Criar usuário
POST /usuarios


Body:

```json
{
  "nome": "Mateus",
  "email": "mateus@email.com",
  "senha": "123456"
}

Listar usuários
GET /usuarios

Paginação:
GET /usuarios?page=1&limit=10

Filtro por nome:
GET /usuarios?nome=mateus

Filtro por email:
GET /usuarios?email=email@email.com

Como rodar o projeto
Instalar dependências:
pip install -r requirements.txt

Rodar aplicação:
python app.py

Servidor:
http://127.0.0.1:5000

Autor
Mateus de Lima Rebola


---

✔ Esse Markdown vai aparecer **bonito no GitHub**  
✔ JSON colorido  
✔ comandos formatados  
✔ estrutura de projeto organizada  
✔ endpoints claros  

---

💡 Agora você já pode subir o projeto.

Se quiser, no próximo passo eu posso te mostrar **como deixar o README ainda mais bonito com badges tipo projetos open-source** (coisa que chama atenção de recrutador).
