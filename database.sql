CREATE DATABASE if NOT EXISTS registro;
-- creamos la base de datos;

use registro;
-- usamos la base de adtos

create TABLE if NOT EXISTS candidatos(
    id int primary key auto_increment,
    nombre TEXT,
    fecha TEXT
);
-- creamos la tabla de candidatos;

create table if NOT EXISTS peticiones(
    id int primary key auto_increment,
    asunto TEXT,
    peticion TEXT
);
-- creamos la tabla de peticiones;

INSERT INTO candidatos (nombre, fecha) values
("SARA", '12.05.2025'),
("abDel", '15/03/2026');
-- insertamos los valores sucios;

INSERT INTO peticiones (asunto, peticion) values 
("postulacion en ciberseguridad, blue team", " buenas, me llamo sara, recien me gradue de la carrera de ciberseguridad, y me gustaria trabajar en su equipo de blue team, gracias por su tiempo"),
("presentacion para CTO", "mi nombre es ABDEL, y me gradue de la carrera de ingenieria informatica mencion computacion, me gustaria ayudarlo con su trabajo haciendo de cto.");
