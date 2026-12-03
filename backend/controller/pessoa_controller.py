from backend.model.service.pessoa_service import PessoaService
from backend.model.entidade.pessoa import Pessoa

class PessoaController:
    def __init__(self):
        self.__service=PessoaService()

    def salvar(self,pessoa:Pessoa) ->Pessoa:
        return self.__service.salvar(pessoa)

    def listar_todos(self):
            return self.__service.listar_todos()

    def atualizar(self,pessoa:Pessoa):
            return self.__service.atualizar(pessoa)

    def buscar_por_id(self,id):
            return self.__service.buscar_por_id(id)

    def excluir(self,id):
          return self.__service.excluir(id)