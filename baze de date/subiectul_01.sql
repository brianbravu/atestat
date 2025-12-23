drop database if exists atestat_01;
create database atestat_01;
use atestat_01;
create table elevi
  (nume char(20), clasa char(3), absente int);
-- 1.
insert into elevi
(nume, clasa, absente)
VALUES
('Popescu', '12A', 100),
('Ionescu', '12A', 0),
('Dumitrescu', '12B', 35),
('Protopoescu', '12C', 2),
('Basescu', '05A', 257);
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

 
