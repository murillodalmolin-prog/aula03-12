from backend.model.entidade.pessoa import Pessoa

class PessoaDAO:
    def __init__(self,mysql_connection):
        self.conn=mysql_connection
        self.__criar_tabela()

    def __criar_tabela(self):
        sql="""
        CREATE TABLE IF NOT EXISTS pessoa(
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(100) NOT NULL,
        idade INT);
        """
        cursor=self.conn.cursor()
        cursor.execute(sql)
        self.conn.commit()

    def buscar_por_id(self,id)->Pessoa:
        sql="SELECT * FROM pessoa WHERE id =%s"
        cursor=self.conn.cursor(dictionary=True)
        cursor.execute(sql,(id,))
        try:
            return Pessoa(**cursor.fetchone())
        except:
            raise ValueError(f"usuario com id {id} não foi encontrado")

    def salvar(self,pessoa)-> Pessoa:
        sql="INSERT INTO pessoa (nome,idade) VALUES (%s,%s)"
        cursor=self.conn.cursor()
        cursor.execute(sql,(pessoa.nome,pessoa.idade))
        self.conn.commit()
        return self.buscar_por_id(cursor.lastrowid)

    def listar_todos(self):
        cursor=self.conn.cursor()
        cursor.execute("SELECT * FROM pessoa")
        try:
            return [Pessoa(*row) for row in cursor.fetchall()]
        except:
            return[]

    def atualizar(self,pessoa):
        cursor=self.conn.cursor()
        cursor.execute("UPDATE pessoa SET nome=%s,idade=%s WHERE id =%s",(pessoa.nome,pessoa.idade,pessoa.id))
        self.conn.commit()
        return self.buscar_por_id(pessoa.id)

    def excluir(self,id):
        cursor=self.conn.cursor()
        cursor.execute("DELETE FROM pessoa WHERE id=%s",(id,))
        self.conn.commit()


        
