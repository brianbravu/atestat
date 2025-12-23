DROP DATABASE if EXISTS atestat_06;
CREATE DATABASE atestat_06;
USE atestat_06;
CREATE TABLE examen
(nume CHAR(20), clasa CHAR(3), nota1 DECIMAL(5,2), nota2 DECIMAL(5,2));
-- 1.
INSERT INTO examen
(nume, clasa, nota1, nota2)
VALUES
('Palidu', '12A', 8, 9),
('Bronzatu', '12A', 8.5, 7.62),
('Alintatu', '12A', 7.85, 6),
('Cumintelu', '12B', 5, 4),
('Incompatibilu', '12B', 6, 8.45);
SELECT * FROM examen;
-- 2.
SELECT nume, clasa, (nota1+nota2)/2 AS media FROM examen 
     WHERE nota1>=5 AND nota2>=5;
-- 3.
delimiter //
CREATE PROCEDURE p()
BEGIN
 SELECT COUNT(nume) FROM examen WHERE nota1>=5 AND nota2>=5 INTO @nr_elevi;
 if @nr_elevi>0 then
  SELECT * FROM examen WHERE nota1>=5 AND nota2>=5 ORDER BY nume;
 ELSE
  SELECT 'Nu exista elevi isteti';
 END if; 
END//
delimiter ;
CALL p();