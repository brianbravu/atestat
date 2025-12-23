-- Daca exista baza de date atestat_27 o sterge
DROP DATABASE if EXISTS atestat_27;
-- Creez baza de date atestat_27
CREATE DATABASE atestat_27;
-- Deschid baza de date pentru utilizare
USE atestat_27;
-- Creez tabela elevi
CREATE TABLE locatar 
  (nume CHAR(20), strada CHAR(20), bloc CHAR(5), ap INT, plata int);
-- 1.
INSERT INTO locatar
(nume, strada, bloc, ap, plata)
VALUES
('Popescu','Tanti_Aglae 134', 'PB 30', 9, 1000),
('Ionescu','Margaretelor 23', 'PB 32', 12, 2600),
('Verescu','Trandafirilor 12', 'AN 2', 100, 3000),
('Bendescu','Zambilelor 100', 'X 30', 102, 2000),
('Pop Ion','Luminitelor 27', 'PB 10', 92, 1500);
-- Afiseaza tabela locatar
SELECT * FROM locatar;
-- 2.
SELECT * FROM locatar ORDER BY bloc, ap;
-- 3.
delimiter \\
CREATE PROCEDURE p()
BEGIN
 SELECT count(nume) FROM locatar WHERE nume='Pop Ion' INTO @nr;
 if @nr=0 then
  SELECT "Nu exista Pop Ion in tabela";
 else
  SELECT plata FROM locatar WHERE nume='Pop Ion';
 end if;  
END \\
delimiter ;
CALL p(); 
