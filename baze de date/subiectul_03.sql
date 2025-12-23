DROP DATABASE if EXISTS atestat_03;
CREATE DATABASE atestat_03;
USE atestat_03;
CREATE TABLE scoala
(nume CHAR(20), clasa CHAR(3), varsta INT);
-- 1.
INSERT INTO scoala
(nume, clasa, varsta)
VALUES
('Palidu', '12A', 18),
('Bronzatu', '12A', 19),
('Alintatu', '12B', 17),
('Cumintelu', '12B', 18),
('Incompatibilu', '12B', 19);
SELECT * FROM scoala;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
 SELECT COUNT(nume) FROM scoala WHERE nume='Ionescu Dan' INTO @nr_elevi;
 if @nr_elevi>0 then
  SELECT clasa FROM scoala WHERE nume='Ionescu Dan';
 else
  INSERT INTO scoala
   (nume, clasa, varsta)  
   values
   ('Ionescu Dan', '12A', 20);
  SELECT * FROM scoala;
 END if; 
END//
delimiter ;
CALL p();
-- 3.
SELECT clasa FROM scoala WHERE nume='Ionescu Dan' INTO @cls;
SELECT * FROM scoala WHERE clasa=@cls;
