drop database if exists atestat_15;
create database atestat_15;
use atestat_15;
create table elevi
  (nume char(15), clasa char(3), varsta int);
-- 1.
insert into elevi
(nume, clasa, varsta)
VALUES
('Popescu', '12A', 10),
('Ionescu', '12A', 17),
('Dumitrescu', '12A', 35),
('Protopoescu', '12A', 12),
('Basescu', '05A', 25);
select * from elevi;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT COUNT(nume) FROM elevi WHERE clasa='12A' and varsta>=18 INTO @nr_elevi;
  if @nr_elevi>0 then
    SELECT * FROM elevi WHERE clasa='12A' and varsta>=18;
  else
    SELECT 'Nu exista nici unul';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
select * from elevi order by nume;
