drop database if exists atestat_21;
create database atestat_21;
use atestat_21;
create table elevi
  (nume char(15), nota1 decimal(5,2), nota2 decimal(5,2), rezultat char(7));
-- 1.
insert into elevi
(nume, nota1, nota2)
VALUES
('Popescu', 1.2, 10.0),
('Ionescu', 1.2, 0),
('Dumitrescu', 1.2, 3.5),
('Protopoescu', 1.2, 2),
('Basescu', 0.5, 2.57);
select * from elevi;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT COUNT(nume) FROM elevi WHERE clasa='12A' INTO @nr_elevi;
  if @nr_elevi=0 then
    SELECT 'Nu exista clasa 12A';
  else
    SELECT MAX(absente) FROM elevi WHERE clasa='12A' INTO @nr_max;
  -- Am calculat nr. maxim de absente din 12A si 
  -- l-am memorat in variabila @nr_max
    SELECT * FROM elevi WHERE clasa='12A' AND absente=@nr_max;
  END if;  
END//
delimiter ;
CALL p();
-- 3.
SELECT SUM(absente) FROM elevi;
