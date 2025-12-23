DROP DATABASE if EXISTS atestat_09;
CREATE DATABASE atestat_09;
USE atestat_09;
CREATE TABLE telefon (
    nume CHAR(30),
    tel char(10),
    adresa char(25),
    impuls int
);
-- 1.
INSERT INTO telefon
(nume, tel, adresa, impuls)
VALUES
('Palidu', '0359111111', 'Trandafirilor 9', 11),
('Bronzatu', '0359857111', 'Narciselor 58', 12),
('Alintatu', '0359785622', 'Strugurilor 12', 13),
('Cumintelu', '0259545444', 'Piersicilor 65', 14),
('Incompatibilu', '0459682692', 'Caiselor 76', 15);
SELECT * FROM telefon;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
 SELECT COUNT(nume) FROM telefon WHERE nume='Scarlat Vasile' and tel='0740123444' INTO @nr_abonati;
  if @nr_abonati>0 then
  delete from telefon where nume='Scarlat Vasile';
 ELSE
  SELECT 'Nu exista un astfel de abonat.';
  END if; 
END//
delimiter ;
CALL p();
-- 3.
SELECT sum(impuls) FROM telefon;
