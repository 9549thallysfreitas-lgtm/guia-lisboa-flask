import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Cria a instância da aplicação Flask
app = Flask(__name__)

# Configuração da Base de Dados SQLite
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
RAIZ_PROJETO = os.path.dirname(BASE_DIR)

# No Vercel só a pasta /tmp permite escrita, por isso a base de dados fica lá.
# No computador fica na raiz do projeto (database.db).
if os.environ.get('VERCEL'):
    CAMINHO_BD = '/tmp/database.db'
else:
    CAMINHO_BD = os.path.join(RAIZ_PROJETO, 'database.db')

app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{CAMINHO_BD}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializa a extensão da Base de Dados
db = SQLAlchemy(app)

# IMPORTANTE: Importar os modelos e as rotas depois de criar app e db
# Isto evita importações circulares e regista as rotas no Flask
from app import models, routes

# Cria as tabelas (se ainda não existirem) e coloca os dados iniciais
with app.app_context():
    db.create_all()
    models.dados_iniciais()
