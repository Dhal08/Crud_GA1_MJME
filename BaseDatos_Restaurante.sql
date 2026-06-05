drop database Restaurante;

create database Restaurante;

use Restaurante;

create table Platillos(
	Id int primary key auto_increment,
    Nombre Varchar (100)
);

create table Usuarios (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    usuario    VARCHAR(50)  NOT NULL UNIQUE,
    password VARCHAR(50)  NOT NULL,
    rol        VARCHAR(20)  NOT NULL DEFAULT 'usuario'
);

INSERT INTO Usuarios (usuario, password, rol)
VALUES ('Mokke', '0201', 'administrador');

