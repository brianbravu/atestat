drop database if exists atestat_12;
create database atestat_12;
use atestat_12;
create table turism
  (denumire char(20), tip char(1), categorie int);
-- 1.
insert into turism
(denumire, tip, categorie)
VALUES
('Popescu', 'H', 1),
('Ionescu', 'M', 4),
('Dumitrescu', 'V', 3),
('Protopoescu', 'C', 2),
('Basescu', 'H', 2);
select * from turism;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT COUNT(denumire) FROM turism WHERE categorie=1 INTO @nr_turism;
  if @nr_turism>0 then
    SELECT * FROM turism WHERE categorie=1;
  else
    SELECT 'Nu exista unitati de categoria 1';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
SELECT * FROM turism WHERE categorie=4;
