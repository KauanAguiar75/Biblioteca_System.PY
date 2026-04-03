from tkinter import *
from tkinter import ttk
from dao.usuario_dao import UsuarioDAO
from dao.livro_dao import LivroDao
from service.biblioteca_service import BibliotecaService
from dao.emprestimo_dao import EmprestimoDAO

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

class EmprestimosView:

    def __init__(self, parent):
        
        self.parent = parent
        self.service = BibliotecaService()
        self.usuario_dao = UsuarioDAO()
        self.livro_dao = LivroDao()
        self.dao = EmprestimoDAO()

        self.frame = Frame(parent, bg="#1e1b18")
        self.frame.pack(fill="both", expand=True)

        self.criar_formulario()
        self.criar_tabela()
        self.carregar_dados()

    def criar_formulario(self):

        frame_form = Frame(self.frame, bg="#1e1b18")
        frame_form.pack(pady=10)

        #Usuarios
        Label(frame_form, text="Usuario", bg="#1e1b18", fg="#f5e6c8").grid(row=0, column=0)
        self.cb_usuario = ttk.Combobox(frame_form, width=25)
        self.cb_usuario.grid(row=1, column=0, padx=5)

        # Livros
        Label(frame_form, text="Livro", bg="#1e1b18", fg="#f5e6c8").grid(row=0, column=1)
        self.cb_livro = ttk.Combobox(frame_form, width=25)
        self.cb_livro.grid(row=1, column=1, padx=10)

        criar_botao(frame_form, "Emprestar", self.emprestar).grid(row=1, column=2, padx=10)
        criar_botao(frame_form, "Devolver", self.devolver).grid(row=1, column=3, padx=5)

    def criar_tabela(self):

        frame_tabela = Frame(self.frame)
        frame_tabela.pack(fill="both", expand=True)

        colunas = ("ID", "Usuario", "Livro", "Data Emprestimos", "Data Devolução")

        self.tree = ttk.Treeview(frame_tabela, columns=colunas, show="headings")

        for col in colunas:
            self.tree.heading(col, text=col)
        
        # Scroll Vertical
        vsb = ttk.Scrollbar(frame_tabela, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)

        # Scroll Horizontal
        hsb = ttk.Scrollbar(frame_tabela, orient="horizontal", command=self.tree.xview)
        self.tree.configure(xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        frame_tabela.grid_rowconfigure(0, weight=1)
        frame_tabela.grid_columnconfigure(0, weight=1)

    def carregar_dados(self):
        
        #Usuarios
        usuarios = self.usuario_dao.listar_usuarios()
        self.usuarios_map = {u[1]: u[0] for u in usuarios}
        self.cb_usuario["values"] = list(self.usuarios_map.keys())

        #Livros disponiveis
        livros = self.livro_dao.listar_disponiveis()
        self.livros_map = {l[1]: l[0] for l in livros}
        self.cb_livro["values"] = list(self.livros_map.keys())

        self.carregar_tabela()

    def carregar_tabela(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        dados = self.dao.listar_emprestimos()

        for d in dados:
            self.tree.insert("", "end", values=d)
    
    def emprestar(self):

        usuario_nome = self.cb_usuario.get()
        livro_nome = self.cb_livro.get()

        if usuario_nome == "" or livro_nome == "":
            return
        
        usuario_id = self.usuarios_map[usuario_nome]
        livro_id = self.livros_map[livro_nome]

        resultado = self.service.emprestar_livro(usuario_id, livro_id)

        print(resultado)

        self.carregar_dados()

    def devolver(self):

        selected = self.tree.focus()

        if not selected:
            return
        
        dados = self.tree.item(selected, "values")

        emprestimo_id = dados[0]
        livro_nome = dados[2]

        livro_id = self.livros_map.get(livro_nome)
        
        if not livro_id:
            livros = self.livro_dao.listar_disponiveis()
            for l in livros:
                if l[1] == livro_nome:
                    livro_id = l[0]
                    break
        
        resultado = self.service.devolver_livro(emprestimo_id, livro_id)

        print(resultado)

        self.carregar_dados()
