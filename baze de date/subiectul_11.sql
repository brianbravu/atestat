drop database if exists atestat_11;
create database atestat_11;
use atestat_11;
CREATE TABLE telefon (
    nume CHAR(30),
    tel char(10),
    impuls int,
    plata int
);
-- 1.
INSERT INTO telefon
(nume, tel, impuls, plata)
VALUES
('Palidu', '0359111111', 9, 11),
('Bronzatu', '0359857111', 58, 12),
('Alintatu', '0359785622', 12, 13),
('Cumintelu', '0259545444', 65, 14),
('Incompatibilu', '0459682692', 76, 15);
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
