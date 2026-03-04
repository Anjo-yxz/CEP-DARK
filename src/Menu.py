from .Key import Key
from .Logo import Logo
import os
from colorama import Fore,Style


class Funcao:
    def __init__(self):
        pass
    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    def all(self):
        while True:
            self.clear()
            l = Logo()
            l.logo() 
        
            escolas = input("\n1 - para CEP\n0 - para Sair\n\nDigita: ")
            
            if escolas == "1":
                k = Key()
                k.pertunta()
                input("\nPressione Enter para voltar ao menu...")
                self.clear()
            
            elif escolas == "0":
                print("saindo...")
                break 


if __name__ == "__main__":
    f = Funcao()
    f.all()