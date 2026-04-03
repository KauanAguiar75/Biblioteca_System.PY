
from database.connection import get_connection

class EmprestimoDAO:

    def registrar_emprestimo(self, emprestimo):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ Insert into emprestimos (usuario_id, livro_id, data_emprestimo)
        Values (%s,%s,%s) 
        """

        cursor.execute(sql, (
            emprestimo.usuario_id,
            emprestimo.livro_id,
            emprestimo.data_emprestimo
        ))

        conn.commit()

        cursor.close()
        conn.close()

    def resgistrar_devolucao(self, emprestimo_id, data_devolução):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ Update emprestimos 
        Set data_devolucao = %s
        Where id = %s 
        """

        cursor.execute(sql, (data_devolução, emprestimo_id))

        conn.commit()

        cursor.close()
        conn.close()

    def listar_emprestimos(self):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ Select e.id, u.nome,l.titulo,
        e.data_emprestimo, e.data_devolucao
        From emprestimos e
        Join usuarios u ON e.usuario_id = u.id
        Join livros l on e.livro_id = l.id
        """

        cursor.execute(sql)

        dados = cursor.fetchall()

        cursor.close()
        conn.close()

        return dados
    
    def listar_ativos(self):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ 
        Select * From emprestimos
        Where data_devolucao IS Null 
        """

        cursor.execute(sql)

        dados = cursor.fetchall()

        cursor.close()
        conn.close()

        return dados
