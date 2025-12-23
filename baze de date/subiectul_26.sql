-- Daca exista baza de date atestat_26 o sterge
DROP DATABASE if EXISTS atestat_26;
-- Creez baza de date atestat_26
CREATE DATABASE atestat_26;
-- Deschid baza de date pentru utilizare
USE atestat_26;
-- Creez tabela elevi
CREATE TABLE elevi 
  (nume CHAR(10), prenume CHAR(10), datan DATE, adresa CHAR(30), clasa CHAR(3));
-- 1.
INSERT INTO elevi
(nume, prenume, datan, adresa, clasa)
VALUES
('Popescu','Ionel','2010-03-23','Trandafirilor 45','12A'),
('Ionescu','George','2012-04-11','Zambilelor 12','12A'),
('Dumitrescu','Mircea','2008-12-12','Lalelelor 25','12A'),
('Cornilescu','Dumitru','2001-11-22','Ghioceilor 26','12B'),
('Iliescu','Ion','2000-05-06','Veteranilor 100','12B');
-- Afiseaza tabela elevi
SELECT * FROM elevi;
-- 2.
SELECT * FROM elevi ORDER BY clasa, nume, prenume;
-- 3.
CREATE TABLE alocatii AS 
   SELECT * FROM elevi WHERE YEAR(datan)>2010;
SELECT * FROM alocatii;   
  


 
