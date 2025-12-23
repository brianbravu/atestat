DROP DATABASE if EXISTS atestat_10;
CREATE DATABASE atestat_10;
USE atestat_10;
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
 SELECT COUNT(nume) FROM telefon WHERE nume='Popescu Maria' INTO @nr_abonati;
  if @nr_abonati>0 then
  select * from telefon where nume='Popescu Maria';
 ELSE
  SELECT 'Nu exista abonatul cu numele Popescu Maria.';
  END if; 
END//
delimiter ;
CALL p();
-- 3.
select max(impuls) from telefon into @max_impuls;
SELECT * FROM telefon where impuls=@max_impuls;
