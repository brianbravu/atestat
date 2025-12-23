DROP DATABASE if EXISTS atestat_02;
CREATE DATABASE atestat_02;
USE atestat_02;
CREATE TABLE elevi
(nume CHAR(20), clasa CHAR(3), absente INT);
-- 1.
INSERT INTO elevi
(nume, clasa, absente)
VALUES
('Palidu', '12A', 200),
('Bronzatu', '12A', 45),
('Alintatu', '12B', 3),
('Cumintelu', '12B', 23),
('Incompatibilu', '12B', 58);
SELECT * FROM elevi;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
 SELECT COUNT(nume) FROM elevi WHERE clasa='12B' INTO @nr_elevi;
 if @nr_elevi=0 then
  SELECT 'Nu exista clasa 12B';
 else
  SELECT * FROM elevi WHERE clasa='12B' AND absente>10;
 END if; 
END//
delimiter ;
CALL p();
-- 3.
DELETE FROM elevi WHERE absente=0;
SELECT * FROM elevi;
