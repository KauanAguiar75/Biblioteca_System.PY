# Biblioteca_System.PY
Cria app de sistema bibliotecario em Python com banco de dados SQL

# Aqui está o Código SQL usado para a criação do Banco de Dados

Create Database biblioteca;
use biblioteca;

Create table if not exists usuarios (
	id int auto_increment primary key,
    nome varchar(100),
    email varchar(100)
);
    
Create table if not exists livros (
	id int auto_increment primary key,
    titulo varchar(150),
    autor varchar(100),
    categoria varchar(50),
    disponivel boolean default True
);

Create table emprestimos (
	id int auto_increment primary key,
    usuario_id int,
    livro_id int,
    data_emprestimo date,
    data_devolucao date,
    
    foreign key (usuario_id) references usuarios(id),
    foreign key (livro_id) references livros(id)
);

select * from usuarios;
select * from emprestimos;
select * from livros;