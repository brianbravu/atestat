drop database if exists atestat_24;
create database atestat_24;
use atestat_24;
create table hotel
  (denumire char(15), nr_cam int, nr_pat int, pret_pat int, pret_cam int);
-- 1.
insert into hotel
(denumire, nr_cam, nr_pat, pret_pat)
VALUES
('The final war', 1, 2, 10),
('Slime attack', 1, 2, 0),
('Car racing', 1, 2, 35),
('Touch the slime', 1, 2, 2),
('Treasure hunter', 0, 5, 257);
select * from hotel;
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
