from database.connection import get_connection

class UsuarioDAO:

    def adicionar_usuario(self, usuario):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ 
        Insert Into usuarios (nome, email)
        Values (%s, %s)
        """

        cursor.execute(sql, (
            usuario.nome,
            usuario.email
        ))

        conn.commit()

        cursor.close()
        conn.close()

    def listar_usuarios(self):

        conn = get_connection()
        cursor = conn.cursor()

        sql = "Select * From usuarios"

        cursor.execute(sql)

        usuarios = cursor.fetchall()

        cursor.close()
        conn.close()

        return usuarios
    
    def deletar_usuario(self, usuario_id):

        conn = get_connection()
        cursor = conn.cursor()

        sql = "Delete From usuarios Where id = %s"

        cursor.execute(sql, (usuario_id,))

        conn.commit()

        cursor.close()
        conn.close()

    def atualizar_usuario(self, usuario):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """ 
        Update usuarios Set nome = %s, email = %s
        Where id = %s
        """

        cursor.execute(sql, (
            usuario.nome,
            usuario.email,
            usuario.id
        ))

        conn.commit()

        cursor.close()
        conn.close()