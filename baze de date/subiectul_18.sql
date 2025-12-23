drop database if exists atestat_18;
create database atestat_18;
use atestat_18;
create table produse
  (denumire varchar(20), pret decimal(7,2), cantitate int);
-- 1.
insert into produse
(denumire, pret, cantitate)
VALUES
('The final war', 10.0, 2),
('Slime attack', 0, 2),
('Car racing', 3.5, 2),
('Touch the slime', 2, 2),
('Epic treasure', 5, 2.57);
select * from produse;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT count(denumire) FROM produse WHERE denumire='mouse' INTO @nr_produse;
  if @nr_produse>0 then
    SELECT pret, cantitate FROM produse WHERE denumire='mouse';
  else
    select 'Nu exista produsul cu denumirea "mouse"';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
select max(pret) from produse into @max_pret;
select * from produse where pret=@max_pret;
