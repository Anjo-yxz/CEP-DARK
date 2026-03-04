import requests
from colorama import Fore,Style

class Key:
    def __init__(self):
        self.resuldado = None
        self.dados_cep = None
        self.dados_bairro = None
        self.dados_localidade = None
        self.dados_estado = None

    def pertunta(self):
        cep = input("Qual seu cep: ") 
        self.__key(cep)
        self.mostra()
    def __key (self,cep):
         base = f"https://viacep.com.br/ws/{cep}/json/"
         try:
            req = requests.get(base)
            d = self.resuldado = req.json()
            self.dados_cep = d["cep"]
            self.dados_bairro = d["bairro"]
            self.dados_localidade = d["localidade"]
            self.dados_estado = d["estado"]

            
         except Exception as e:
             print(f"Erro {e}")
    def mostra(self):
        if self.resuldado:
            print(f"Seu Cep: {self.dados_cep}\nSeu Estado: {self.dados_estado}\nSeu bairro: {self.dados_bairro}\nSua localidade: {self.dados_localidade}")
        else:
            print("Falha")

