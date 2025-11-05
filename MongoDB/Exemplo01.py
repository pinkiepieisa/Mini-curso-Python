import pandas as pd
from pymongo import MongoClient

#! Configurações do banco de dados
#! Criando e importando dados a um database/collection no mongodb
client = MongoClient('mongodb://localhost:37017')
db = client['SAOPAULO']
collection = db['MetroSP']

#! Lê o arquivo CSV
csv_file = 'NBA.csv'
data = pd.read_csv(csv_file)

#! Converter o DataFrame para uma lista de dicionários
data_dict = data.to_dict('records')

#! Insere os dados no MongoDB
collection.insert_many(data_dict)

print("Dados inseridos com sucesso!")
