from dao.livro_dao import LivroDao
from dao.emprestimo_dao import EmprestimoDAO
from models.emprestimo import Emprestimo
from datetime import date

class BibliotecaService:

    def __init__(self):
        self.livro_dao = LivroDao()
        self.emprestimo_dao = EmprestimoDAO()

    def emprestar_livro(self, usuario_id, livro_id):

        #Verifica Disponibilidade
        if not self.livro_dao.verificar_disponibilidade(livro_id):
            return "Livro indisponivel"
        
        data = date.today()

        emprestimo = Emprestimo(None, usuario_id, livro_id, data)

        #Registra emprestimo
        self.emprestimo_dao.registrar_emprestimo(emprestimo)

        #Atualiza livro
        self.livro_dao.atualizar_disponibilidade(livro_id, False)

        return "Livro emprestado com sucesso"
    
    def devolver_livro(self, emprestimo_id, livro_id):

        data = date.today()

        self.emprestimo_dao.resgistrar_devolucao(emprestimo_id, data)

        self.livro_dao.atualizar_disponibilidade(livro_id, True)

        return "Livro devolvido com sucesso"
    
    def verificar_atraso(self, data_emprestimo):

        hoje = date.today()

        dias = (hoje - data_emprestimo).days

        if dias > 7:
            return f"Atrasado {dias - 7} dias"
        
        return "No prazo"