from database.connection import get_connection

class LivroDao:

    #Funções Ligadas Diretamente ao Sistema
    def adicionar_livro(self, livro):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ 
        Insert Into livros (titulo, autor, categoria, disponivel) 
        Values (%s,%s,%s,%s)    
        """

        cursor.execute(sql, (
            livro.titulo,
            livro.autor,
            livro.categoria,
            livro.disponivel
        ))

        conn.commit()

        cursor.close()
        conn.close()

    def atualizar_livro(self, livro):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ Update livros Set titulo = %s,
        autor = %s, categoria = %s
        Where id = %s 
        """

        cursor.execute(sql, (livro.titulo, livro.autor, livro.categoria, livro.id))

        conn.commit()

        cursor.close()
        conn.close()
    
    def deletar_livros(self, livro_id):

        conn = get_connection()
        cursor = conn.cursor()

        sql = "Delete From livros Where id = %s"

        cursor.execute(sql, (livro_id,))

        conn.commit()

        cursor.close()
        conn.close()

    #Faz Buscas Dentro do Banco de Dados
    def listar_livros(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("Select * From livros")

        dados = cursor.fetchall()

        cursor.close()
        conn.close()

        return dados
    
    def buscar_titulos(self, titulo):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ 
        Select * From livros 
        Where titulo Like %s
        """

        cursor.execute(sql, (f"%{titulo}%",))

        dados = cursor.fetchall()

        cursor.close()
        conn.close()

        return dados
    
    def buscar_autor(self, autor):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ 
        Select * from livros 
        Where autor Like %s 
        """

        cursor.execute(sql, (f"%{autor}%",))

        dados = cursor.fetchall()

        cursor.close()
        conn.close()

        return dados
    
    #Checa Disponibilidade dos Livros
    def atualizar_disponibilidade(self, livro_id, disponivel):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ Update livros
        Set disponivel = %s 
        Where id = %s
        """

        cursor.execute(sql, (disponivel, livro_id))

        conn.commit()

        cursor.close()
        conn.close

    def listar_disponiveis(self):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ 
        Select * From livros
        Where disponivel = TRUE 
        """

        cursor.execute(sql)

        dados = cursor.fetchall()

        cursor.close()
        conn.close()

        return dados
    
    def verificar_disponibilidade(self, livro_id):

        conn = get_connection()
        cursor = conn.cursor()

        sql = "Select disponivel From livros Where id = %s"

        cursor.execute(sql, (livro_id,))

        resultado = cursor.fetchone()

        cursor.close()
        conn.close()

        return resultado[0]
