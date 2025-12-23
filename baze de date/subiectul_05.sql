DROP DATABASE if EXISTS atestat_05;
CREATE DATABASE atestat_05;
USE atestat_05;
CREATE TABLE examen
(nume CHAR(20), nota1 DECIMAL(5,2), nota2 DECIMAL(5,2), media DECIMAL(5,2));
-- 1.
INSERT INTO examen
(nume, nota1, nota2)
VALUES
('Palidu', 8, 9),
('Bronzatu', 8.5, 7.62),
('Alintatu', 7.85, 6),
('Cumintelu', 5, 4),
('Incompatibilu', 6, 8.45);
SELECT * FROM examen;
-- 2.
UPDATE examen 
   SET media=(nota1+nota2)/2 WHERE nota1>=5 AND nota2>=5;
SELECT * FROM examen;   
-- 3.
delimiter //
CREATE PROCEDURE p()
BEGIN
 SELECT COUNT(media) FROM examen WHERE media>=5 INTO @nr_elevi;
 if @nr_elevi>0 then
  SELECT * FROM examen WHERE media>=5 ORDER BY nume;
 ELSE
  SELECT 'Nu exista elevi isteti';
 END if; 
END//
delimiter ;
CALL p();
