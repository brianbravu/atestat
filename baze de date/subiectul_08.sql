DROP DATABASE if EXISTS atestat_08;
CREATE DATABASE atestat_08;
USE atestat_08;
CREATE TABLE telefon (
    nume CHAR(30),
    tel char(10),
    adresa char(25)
);
-- 1.
INSERT INTO telefon
(nume, tel, adresa)
VALUES
('Palidu', '0359111111', 'Trandafirilor 9'),
('Bronzatu', '0359857111', 'Narciselor 58'),
('Alintatu', '0359785622', 'Strugurilor 12'),
('Cumintelu', '0259545444', 'Piersicilor 65'),
('Incompatibilu', '0459682692', 'Caiselor 76');
SELECT * FROM telefon;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
 SELECT COUNT(nume) FROM telefon WHERE tel='0359123456' INTO @nr_abonati;
  if @nr_abonati=0 then
  INSERT INTO telefon
	(nume, tel, adresa)
	VALUES
	('Popescu', '0359123456', 'Transilvaniei 31');
 ELSE
  SELECT 'Exista deja un abonat cu acelasi numar de telefon.';
  END if; 
END//
delimiter ;
CALL p();
-- 3.
SELECT * FROM telefon order by nume;
