drop database if exists atestat_14;
create database atestat_14;
use atestat_14;
create table bibliot
  (autor char(20), titlu char(20), editura char(10), an int);
-- 1.
insert into bibliot
(autor, titlu, editura, an)
VALUES
('Slavici', 'Mara', 'Oradea', 1894),
('Slavici', 'Moara cu noroc', 'Beius', 1881),
('Sadoveanu', 'Baltagul', 'Marghita', 1930),
('Dostoievski', 'Razboi si pace', 'Salonta', 1865),
('Voiculescu', 'Aci sosi pe vremuri', 'Pitesti', 1923);
select * from bibliot;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT COUNT(autor) FROM bibliot WHERE autor='Sadoveanu' INTO @nr_bibliot;
  if @nr_bibliot>0 then
    SELECT * FROM bibliot WHERE autor='Sadoveanu';
  else
    SELECT 'Nu exista nicio carte.';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
SELECT * FROM bibliot order by an;
