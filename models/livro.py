class Livro:

    def __init__(self, id, titulo, autor, categoria, disponivel=True):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.categoria = categoria
        self.disponivel = disponivel

    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.categoria})"