from app import db


# Modelo da tabela de Restaurantes
class Restaurante(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    zona = db.Column(db.String(100), nullable=False)
    especialidade = db.Column(db.String(100), nullable=False)
    preco = db.Column(db.String(20), nullable=False)  # Barato, Médio, Caro


# Modelo da tabela de Locais Turísticos
class Local(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.String(500), nullable=False)
    link = db.Column(db.String(300), nullable=False)    # artigo da Wikipédia
    imagem = db.Column(db.String(500), nullable=False)  # endereço da fotografia


# Dados iniciais: só são inseridos quando a tabela está vazia
def dados_iniciais():
    if Restaurante.query.count() == 0:
        db.session.add_all([
            Restaurante(nome='Café Histórico de Belém', zona='Belém',
                        especialidade='Pastéis de Nata', preco='Barato'),
            Restaurante(nome='Taverna do Fado', zona='Alfama',
                        especialidade='Bacalhau e Fado', preco='Médio'),
            Restaurante(nome='Mercado do Cais', zona='Cais do Sodré',
                        especialidade='Peixe Fresco e Marisco', preco='Caro'),
        ])

    if Local.query.count() == 0:
        db.session.add_all([
            Local(
                nome='Torre de Belém',
                descricao='Construída no século XVI às margens do Rio Tejo, a Torre de Belém é um dos monumentos '
                          'mais emblemáticos do estilo manuelino e simboliza a era das navegações portuguesas.',
                link='https://pt.wikipedia.org/wiki/Torre_de_Bel%C3%A9m',
                imagem='https://upload.wikimedia.org/wikipedia/commons/thumb/f/fa/'
                       'Bel%C3%A9m_Tower_in_Lisbon%2C_Portugal.jpg/330px-Bel%C3%A9m_Tower_in_Lisbon%2C_Portugal.jpg'),
            Local(
                nome='Castelo de São Jorge',
                descricao='Localizado numa das colinas mais altas de Lisboa, este castelo medieval oferece uma '
                          'vista panorâmica incrível sobre toda a cidade e o Rio Tejo.',
                link='https://pt.wikipedia.org/wiki/Castelo_de_S%C3%A3o_Jorge',
                imagem='https://upload.wikimedia.org/wikipedia/commons/thumb/1/17/'
                       'Castelo_de_S%C3%A3o_Jorge_%2810251035013%29.jpg/'
                       '330px-Castelo_de_S%C3%A3o_Jorge_%2810251035013%29.jpg'),
            Local(
                nome='Bairro da Alfama',
                descricao='O bairro mais antigo de Lisboa, famoso pelas ruas estreitas, varandas com roupa a '
                          'secar e pelo som do Fado a ecoar pelas tavernas.',
                link='https://pt.wikipedia.org/wiki/Alfama',
                imagem='https://upload.wikimedia.org/wikipedia/commons/thumb/c/c1/'
                       'Alfama%2C_Lisboa_-_2010-09-09.jpg/250px-Alfama%2C_Lisboa_-_2010-09-09.jpg'),
        ])

    db.session.commit()
