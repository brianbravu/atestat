drop database if exists atestat_28;
create database atestat_28;
use atestat_28;
create table telefon
  (nume char(10), prenume char(10), telefon char(10), valoare decimal(7,2), achitat bit);
-- 1.
insert into telefon
(nume, prenume, telefon, valoare, achitat)
VALUES
('Popescu', 'Ionel', '0359123456', 10.0, 1),
('Ionescu', 'George', '0359423652',  0, 1),
('Dumitrescu', 'Mircea', '0359422952', 3.5, 1),
('Cornilescu', 'Dumitru', '0770118181', 2, 1),
('Basescu', 'Traian', '0770112005', 2.57, 0);
select * from telefon;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT count(nume) FROM telefon WHERE achitat=0 INTO @nr_pers;
  if @nr_pers>0 then
    SELECT * FROM telefon WHERE achitat=0 order by nume;
  else
    SELECT 'Nu exista nicio persoana care nu a achitat factura de telefon.';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
insert into telefon
(nume, prenume, telefon, valoare, achitat)
VALUES
('Mocanu', 'Mircea', '0359002626', 49, 1);
select * from telefon;
