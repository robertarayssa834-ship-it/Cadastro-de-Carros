import json
import os

class BaseModel:
     arquivo = "" 

     def salvar(self,dados):
          lista = self.carregar_todos()
          lista.append(dados)

          with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(lista, f, indent=4, ensure_ascii=False)

     def carregar_todos(self):
          if not os.path.exists(self.arquivo):
            return []
    
    
     
          with open(self.arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    
    
        