from  pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["Teste"]
collection = db["NBA"]

def search_mongo(field, value):
    query = {field:{"$regex": value, "$options": "$"}}
    results = collection.find(query)
    return list(results)


print("Pesquisar no NBA")
campo = input("Digite o nome do campo: ")
valor = input("Digite o valor: ")

resultado = search_mongo(campo, valor)
print("Resultado da pesquisa: ")
for doc in resultado:
    print(doc)
