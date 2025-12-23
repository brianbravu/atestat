drop database if exists atestat_23;
create database atestat_23;
use atestat_23;
create table clasa
  (nume char(30), den_p char(30), limbaj char(20), nota_p decimal(5,2), nota_b decimal(5,2), media decimal(5,2));
-- 1.
insert into clasa
(nume, den_p, limbaj, nota_p, nota_b)
VALUES
('Popescu', 'The final war game', 'Python', 1.2, 10.0),
('Ionescu', 'Slime attack game', 'Java',  1.2, 0),
('Dumitrescu', 'Car racing game', 'Python', 1.2, 3.5),
('Protopoescu', 'Touch the slime game', 'Python', 1.2, 2),
('Basescu', 'Epic treasure hunter game', 'Python', 0.5, 2.57);
select * from clasa;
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
