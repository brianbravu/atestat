drop database if exists atestat_30;
create database atestat_30;
use atestat_30;
create table carti
  (autor char(10), titlu char(10), anapar int, nre int, pret decimal(7,2));
-- 1.
insert into carti
(autor, titlu, anapar, nre, pret)
VALUES
('Slavici', 'Mara', 1894, 1, 10.0),
('Slavici', 'Moara cu n', 1881,  1, 0),
('Sadoveanu', 'Baltagul', 1930, 1, 3.5),
('Dostoevski', 'Razboi sip', 1865, 1, 2),
('Voiculescu', 'Aci sosi v', 1923, 0, 2.57);
select * from carti;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT count(autor) FROM carti WHERE anapar>=1990 and anapar<=2010 INTO @nr_carti;
  if @nr_carti>0 then
    SELECT autor, titlu, anapar, nre FROM carti WHERE anapar>=1990 and anapar<=2010;
  else
    SELECT 'Nu exista astfel de carti.';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
drop autor, titlu, anapar, nre, pret FROM carti where nre=0;
