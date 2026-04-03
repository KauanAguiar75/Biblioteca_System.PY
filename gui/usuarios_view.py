from tkinter import *
from tkinter import ttk
from dao.usuario_dao import UsuarioDAO
from models.usuario import Usuario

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


class UsuariosView:

    def __init__(self, parent):
        
        self.parent = parent
        self.dao = UsuarioDAO()
        self.usuario_selecionado = None

        self.frame = Frame(parent, bg="#1e1b18")
        self.frame.pack(fill="both", expand=True)

        self.criar_formulario()
        self.criar_tabela()
        self.carregar_usuarios()

    def criar_formulario(self):

        frame_form = Frame(self.frame, bg="#1e1b18")
        frame_form.pack(padx=10)

        Label(frame_form, text="Nome", bg="#1e1b18", fg="#f5e6c8").grid(row=0, column=0, padx=5)
        self.entry_nome = Entry(frame_form, width=30, bg="#2c2621", fg="#f5e6c8", insertbackground="white")
        self.entry_nome.grid(row=1, column=0, padx=5)

        Label(frame_form, text="Email", bg="#1e1b18", fg="#f5e6c8").grid(row=0, column=1, padx=5)
        self.entry_email = Entry(frame_form, width=30, bg="#2c2621", fg="#f5e6c8", insertbackground="white")
        self.entry_email.grid(row=1, column=1, padx=5)

        criar_botao(frame_form, "Cadastrar", self.adicionar_usuario).grid(row=1, column=2, padx=5)
        criar_botao(frame_form, "Atualizar", self.atualizar_usuario).grid(row=1, column=3, padx=5)
        criar_botao(frame_form, "Deletar", self.deletar_usuario).grid(row=1, column=4, padx=5)

    def criar_tabela(self):

        colunas = ("ID", "Nome", "Email")

        self.tree = ttk.Treeview(self.frame, columns=colunas, show="headings")

        for col in colunas:
            self.tree.heading(col, text=col)

        self.tree.column("ID", width=50)
        self.tree.column("Nome", width=200)
        self.tree.column("Email", width=250)

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def carregar_usuarios(self):

        for item in self.tree.get_children():
            self.tree.delete(item)
        
        usuarios = self.dao.listar_usuarios()

        for u in usuarios:
            self.tree.insert("", "end", values=u)
    
    def on_select(self, event):

        selected = self.tree.focus()

        if not selected:
            return
        
        dados = self.tree.item(selected, "values")

        self.usuario_selecionado = dados[0]

        self.entry_nome.delete(0, END)
        self.entry_email.delete(0, END)

        self.entry_nome.insert(0, dados[1])
        self.entry_email.insert(0, dados[2])

    def adicionar_usuario(self):

        nome = self.entry_nome.get()
        email = self.entry_email.get()

        if nome == "" or email == "":
            return
        
        usuario = Usuario(None, nome, email)

        self.dao.adicionar_usuario(usuario)

        self.limpar_campos()
        self.carregar_usuarios()

    def atualizar_usuario(self):

        if not self.usuario_selecionado:
            return
        
        nome = self.entry_nome.get()
        email = self.entry_email.get()

        usuario = Usuario(self.usuario_selecionado, nome, email)

        self.dao.atualizar_usuario(usuario)

        self.limpar_campos()
        self.carregar_usuarios()

    def deletar_usuario(self):

        if not self.usuario_selecionado:
            return
        
        self.dao.deletar_usuario(self.usuario_selecionado)

        self.limpar_campos()
        self.carregar_usuarios()

    def limpar_campos(self):

        self.entry_nome.delete(0, END)
        self.entry_email.delete(0, END)

        self.usuario_selecionado = None