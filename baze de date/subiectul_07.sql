DROP DATABASE if EXISTS atestat_07;
CREATE DATABASE atestat_07;
USE atestat_07;
CREATE TABLE produse (
    denumire CHAR(20),
    pret DECIMAL(7 , 2 ),
    cantitate INT
);
-- 1.
INSERT INTO produse
(denumire, pret, cantitate)
VALUES
('Palidu', 8.62, 9),
('Bronzatu', 8.5, 7),
('Alintatu', 7.85, 6),
('Cumintelu', 5.45, 4),
('Incompatibilu', 6, 8);
SELECT * FROM produse;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
 SELECT COUNT(denumire) FROM produse WHERE cantitate=0 INTO @nr_produse;
 if @nr_produse>0 then
  delete from produse where cantitate=0;
 ELSE
  SELECT 'Nu exista produse care au stocul 0.';
  END if; 
END//
delimiter ;
CALL p();
-- 3.
update produse set pret=1.1*pret;
SELECT * FROM produse;
