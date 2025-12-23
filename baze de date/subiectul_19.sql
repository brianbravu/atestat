drop database if exists atestat_19;
create database atestat_19;
use atestat_19;
create table produse
  (denumire char(15), pret decimal(7,2), cantitate int);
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
  SELECT count(denumire) FROM produse WHERE denumire='tastatura' INTO @nr_produse;
  if @nr_produse>0 then
    SELECT pret, cantitate FROM produse WHERE denumire='tastatura';
  else
    insert into produse
	(denumire, pret, cantitate)
	VALUES
	('tastatura', 11.57, 25);
    select * from produse;
  END if;  
END//
delimiter ;
CALL p();
-- 3.
update produse set pret=1.19*pret;
SELECT * FROM produse;
