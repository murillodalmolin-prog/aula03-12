from backend.model.dao.pessoa_dao import PessoaDAO
from backend.db.config import MySQLConnection
from backend.model.dao.pessoa_dao import Pessoa

class PessoaService:
    def __init__(self):
        self.__conn= MySQLConnection().connect()
        self.__dao=PessoaDAO(self.__conn)

    def salvar(self,pessoa:Pessoa) ->Pessoa:
            return self.__dao.salvar(pessoa)
    
    def listar_todos(self):
            return self.__dao.listar_todos()
    
    def atualizar(self,pessoa:Pessoa):
            return self.__dao.atualizar(pessoa)
    
    def buscar_por_id(self,id):
            return self.__dao.buscar_por_id(id)
    
    def excluir(self,id):
            return self.__dao.excluir(id)