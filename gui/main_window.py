from tkinter import *
from tkinter import ttk
from gui.livros_view import Livrosview
from gui.emprestimos_view import EmprestimosView
from gui.usuarios_view import UsuariosView
from gui.dashboard_view import DashboardView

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

class MainWindow:

    def __init__(self):
        
        self.root = Tk()
        self.root.title("Codex Librorum")
        self.root.geometry("900x600")
        self.root.configure(bg="#1e1b18")

        self.style = ttk.Style()
        self.style.theme_use("default")

        self.configurar_estilo()

        self.criar_layout()

        self.tela_dashboard()

    def configurar_estilo(self):

        self.style.configure(
            "Treeview",
            background="#2c2621",
            foreground="#f5e6c8",
            fieldbackground="#2c2621",
            rowheight=25
        )

        self.style.configure(
            "Treeview.Heading",
            background="#1e1b18",
            foreground="#c9a66b",
            font=("Garamond", 12, "bold")
        )

        self.style.map(
            "Treeview",
            background=[("selected", "#c9a66b")],
            foreground=[("selected", "black")]
        )

        self.style.configure(
            "TCombobox",
            fieldbackground="#2c2621",
            background="#2c2621",
            foreground="#f5e6c8",
            arrowcolor="#c9a66b"
        )
        

    def criar_layout(self):

        # Header
        frame_top = Frame(self.root, height=60, bg="#2c2621")
        frame_top.pack(fill="x")

        titulo = Label(
            frame_top,
            text="Codex Librorum",
            font=("Garamond", 20, "bold"),
            bg="#2c2621",
            fg="#c9a66b"
        )
        titulo.pack(pady=10)

        # Menu 
        frame_menu = Frame(self.root, height=40)
        frame_menu.pack(fill="x")

        criar_botao(frame_menu, "Livros", self.tela_livros).pack(side="left", padx=5, pady=5)
        criar_botao(frame_menu, "Usuários", self.tela_usuarios).pack(side="left", padx=5, pady=5)
        criar_botao(frame_menu, "Empréstimos", self.tela_emprestimos).pack(side="left", padx=5, pady=5)

        #Area principal
        self.frame_content = Frame(self.root, bg="white")
        self.frame_content.pack(fill="both", expand=True)

    def limpar_tela(self):
        for widget in self.frame_content.winfo_children():
            widget.destroy()

    #Telas Adicionais

    def tela_dashboard(self):
        self.limpar_tela()
        DashboardView(self.frame_content)

    def tela_livros(self):
        self.limpar_tela()
        Livrosview(self.frame_content)

    def tela_usuarios(self):
        self.limpar_tela()
        UsuariosView(self.frame_content)
    
    def tela_emprestimos(self):
        self.limpar_tela()
        EmprestimosView(self.frame_content)

    def run(self):
        self.root.mainloop()
