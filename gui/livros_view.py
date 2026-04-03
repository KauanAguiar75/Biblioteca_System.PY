from tkinter import *
from tkinter import ttk
from dao.livro_dao import LivroDao
from models.livro import Livro

def criar_botao(parent, texto, comando):

    return Button(
        parent,
        text=texto,
        command=comando,
        bg="#2c2621",
        fg="#f5e6c8",
        activebackground="#c9a66b",
        activeforeground="black",
        font=("Garamond", 11, "bold"),
        relief="flat",
        bd=0,
        padx=10,
        pady=5,
        cursor="hand2"
    )

class Livrosview:

    def __init__(self, parent):
        
        self.parent = parent
        self.dao = LivroDao()

        self.frame = Frame(parent, bg="#1e1b18")
        self.frame.pack(fill="both", expand=True)

        self.criar_formulario()
        self.criar_tabela()
        self.carregar_livros()
        self.livro_selecionado = None

    def criar_formulario(self):

        frame_form = Frame(self.frame, bg="#1e1b18")
        frame_form.pack(pady=10)
        
        Label(frame_form, text="Titulo", bg="#1e1b18", fg="#f5e6c8").grid(row=0, column=0, padx=5)
        self.entry_titulo = Entry(frame_form, width=25, bg="#2c2621", fg="#f5e6c8", insertbackground="white")
        self.entry_titulo.grid(row=1, column=0, padx=5)

        Label(frame_form, text="Autor", bg="#1e1b18", fg="#f5e6c8").grid(row=0, column=1, padx=5)
        self.entry_autor = Entry(frame_form, width=25, bg="#2c2621", fg="#f5e6c8", insertbackground="white")
        self.entry_autor.grid(row=1, column=1, padx=5)

        Label(frame_form, text="Categoria", bg="#1e1b18", fg="#f5e6c8").grid(row=0, column=2, padx=5)
        self.entry_categoria = Entry(frame_form, width=25, bg="#2c2621", fg="#f5e6c8", insertbackground="white")
        self.entry_categoria.grid(row=1, column=2, padx=5)

        criar_botao(frame_form, "Cadastrar", self.adicionar_livro).grid(row=1, column=3, padx=10)
        criar_botao(frame_form, "Atualizar", self.atualizar_livro).grid(row=1, column=4, padx=5)
        criar_botao(frame_form, "Deletar", self.deletar_livros).grid(row=1, column=5, padx=5)

    def criar_tabela(self):

        colunas = ("ID", "Titulo", "Autor", "Categoria", "Disponivel")

        self.tree = ttk.Treeview(self.frame, columns=colunas, show="headings")

        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def limpar_campos(self):

        self.entry_titulo.delete(0, END)
        self.entry_autor.delete(0, END)
        self.entry_categoria.delete(0, END)

        self.livro_selecionado = None

    def carregar_livros(self):

        for item in self.tree.get_children():
            self.tree.delete(item)
        
        livros = self.dao.listar_livros()

        for livro in livros:

            id_livro = livro[0]
            titulo = livro[1]
            autor = livro[2]
            categoria = livro[3]
            disponivel = "Sim" if livro[4] == 1 else "Não"

            self.tree.insert("", "end", values=(id_livro, titulo, autor, categoria, disponivel))

    def adicionar_livro(self):

        titulo = self.entry_titulo.get()
        autor = self.entry_autor.get()
        categoria = self.entry_categoria.get()

        if titulo == "" or autor == "" or categoria == "":
            return

        livro = Livro(None, titulo, autor, categoria)

        self.dao.adicionar_livro(livro)

        self.entry_titulo.delete(0, END)
        self.entry_autor.delete(0, END)
        self.entry_categoria.delete(0, END)

        self.carregar_livros()

    def atualizar_livro(self):

        if not self.livro_selecionado:
            return
        
        titulo = self.entry_titulo.get()
        autor = self.entry_autor.get()
        categoria = self.entry_categoria.get()

        livro = Livro(self.livro_selecionado, titulo, autor, categoria)

        self.dao.atualizar_livro(livro)

        self.limpar_campos()
        self.carregar_livros()

    def deletar_livros(self):

        if not self.livro_selecionado:
            return
        
        self.dao.deletar_livros(self.livro_selecionado)

        self.limpar_campos()
        self.carregar_livros()

    def on_select(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        dados = self.tree.item(selected, "values")

        self.livro_selecionado = dados[0]

        # Preencher Campos
        self.entry_titulo.delete(0, END)
        self.entry_autor.delete(0, END)
        self.entry_categoria.delete(0, END)

        self.entry_titulo.insert(0, dados[1])
        self.entry_autor.insert(0, dados[2])
        self.entry_categoria.insert(0, dados[3])