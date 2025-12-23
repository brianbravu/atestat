drop database if exists atestat_25;
create database atestat_25;
use atestat_25;
create table olimp
  (denumire char(10), pret int, marime int, fel char(1));
-- 1.
insert into olimp
(denumire, pret, marime, fel)
VALUES
('Adidas', 100, 41, 'B'),
('Sprandi',  200, 42, 'F'),
('Sketchers', 300, 43, 'B'),
('Nike', 400, 44, 'F'),
('Reebok', 500, 45, 'B');
select * from olimp;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT count(denumire) FROM olimp WHERE marime=42 INTO @nr_pantofi;
  if @nr_pantofi>0 then
    SELECT * FROM olimp WHERE marime=42;
  else
    SELECT 'Nu exista articolele barbatesti cu marimea 42.';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
select max(pret) from olimp where fel='F' into @max_pret;
select * from olimp where fel='F' and pret=@max_pret;

