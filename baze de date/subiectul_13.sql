drop database if exists atestat_13;
create database atestat_13;
use atestat_13;
create table bibliot
  (autor char(20), titlu char(20), editura char(10));
-- 1.
insert into bibliot
(autor, titlu, editura)
VALUES
('Slavici', 'Mara', 'Oradea'),
('Slavici', 'Moara cu noroc', 'Beius'),
('Sadoveanu', 'Baltagul', 'Marghita'),
('Dostoievski', 'Razboi si pace', 'Salonta'),
('Voiculescu', 'Aci sosi pe vremuri', 'Pitesti');
select * from bibliot;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT COUNT(autor) FROM bibliot WHERE titlu='Pe culmile disperarii' INTO @nr_bibliot;
  if @nr_bibliot>0 then
    SELECT * FROM bibliot WHERE titlu='Pe culmile disperarii';
  else
    SELECT 'Nu exista o carte al carei titlu este "Pe culmile disperarii".';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
SELECT * FROM bibliot WHERE editura='All';
