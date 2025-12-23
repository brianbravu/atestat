drop database if exists atestat_29;
create database atestat_29;
use atestat_29;
create table produse
  (denumire char(15), cantitate int, pret decimal(8,2), dataex date);
-- 1.
insert into produse
(denumire, cantitate, pret, dataex)
VALUES
('The final war', 2, 10.0, '2010-03-23'),
('Slime attack', 2, 0, '2012-04-11'),
('Car racing', 2, 3.5, '2008-12-12'),
('Touch the slime', 2, 2, '2001-11-22'),
('Epic treasure', 5, 2.57, '2000-05-06');
select * from produse;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT avg(nume) FROM clasa WHERE nota_p>=7 and nota_b>=7 INTO @nr_elevi;
  if @nr_elevi>0 then
    SELECT * FROM carti WHERE an_apar>2000 order by an_apar;
  else
    SELECT 'Nu exista carti tiparite după anul 2000.';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
insert into carti
(autor, titlu, editura, an_apar)
VALUES
('Thomas Mann', 'Muntele vrăjit', 'Corint', 2009);
SELECT * FROM carti;
