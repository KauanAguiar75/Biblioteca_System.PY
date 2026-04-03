from tkinter import *
from dao.livro_dao import LivroDao
from dao.usuario_dao import UsuarioDAO
from dao.emprestimo_dao import EmprestimoDAO

class DashboardView:

    def __init__(self, parent):
        
        self.parent = parent

        self.livro_dao = LivroDao()
        self.usuario_dao = UsuarioDAO()
        self.emprestimo_dao = EmprestimoDAO()

        self.frame = Frame(parent, bg="#1e1b18")
        self.frame.pack(fill="both", expand=True)

        self.criar_dashboard()

    def criar_dashboard(self):

        subtitle = Label(
            self.frame,
            text="Arquivo e Gestão de Conhecimento",
            font=("Garamond", 24),
            bg="#1e1b18",
            fg="#f5e6c8"
        )
        subtitle.pack(pady=20)

        frame_cards = Frame(self.frame, bg="#1e1b18")
        frame_cards.pack(pady=30)

        total_livros = len(self.livro_dao.listar_livros())
        total_usuarios = len(self.usuario_dao.listar_usuarios())
        emprestimos_ativos = len(self.emprestimo_dao.listar_ativos())

        self.criar_card(frame_cards, "Livros", total_livros, 0)
        self.criar_card(frame_cards, "Usuarios", total_usuarios, 1)
        self.criar_card(frame_cards, "Empréstimos", emprestimos_ativos, 2)

    def criar_card(self, parent, titulo, valor, coluna):

        card = Frame(
            parent,
            bg="#2c2621",
            bd=1,
            relief="solid"
        )
        card.grid(row=0, column=coluna, padx=20)

        titulo_label = Label(
            card,
            text=titulo,
            font=("Garamond", 14, "bold"),
            bg="#2c2621",
            fg="#c9a66b"
        )
        titulo_label.pack(pady=(10,5), padx=20)

        valor_label = Label(
            card,
            text=str(valor),
            font=("Garamond", 20, "bold"),
            bg="#2c2621",
            fg="#f5e6c8"
        )
        valor_label.pack(pady=(0,10))


