drop database if exists atestat_22;
create database atestat_22;
use atestat_22;
create table carti
  (autor char(20), titlu char(20), editura char(10), an_apar int);
-- 1.
insert into carti
(autor, titlu, editura, an_apar)
VALUES
('Slavici', 'Mara', 'Oradea', 1894),
('Slavici', 'Moara cu noroc', 'Beius', 1881),
('Sadoveanu', 'Baltagul', 'Marghita', 1930),
('Dostoievski', 'Razboi si pace', 'Salonta', 1865),
('Voiculescu', 'Aci sosi pe vremuri', 'Pitesti', 1923);
select * from carti;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT COUNT(autor) FROM carti WHERE an_apar>2000 INTO @nr_carti;
  if @nr_carti>0 then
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
