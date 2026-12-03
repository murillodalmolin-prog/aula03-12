import mysql.connector

class MySQLConnection:
    def __init__(self):
        self.config={
            "host":"localhost",
            "user":"root",
            "password":"ifprquedas",
            "database":"poo_aula"
        }
        self.__criar_banco_dados()

    def __criar_banco_dados(self):
        temp_config=self.config.copy()
        temp_config.pop("database")

        conn=mysql.connector.connect(**temp_config)
        cursor=conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.config["database"]}")
        conn.commit()

    def connect(self):
        return mysql.connector.connect(**self.config)