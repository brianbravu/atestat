drop database if exists atestat_20;
create database atestat_20;
use atestat_20;
create table elevi
  (nume char(15), clasa char(4), profil char(10), media decimal(5,2));
-- 1.
insert into elevi
(nume, clasa, profil, media)
VALUES
('Popescu', '12E', 'real', 10.0),
('Ionescu', '12E', 'uman', 1.25),
('Dumitrescu', '12E', 'tehnic', 3.5),
('Protopoescu', '12E', 'economic', 2),
('Basescu', '12E', 'real', 2.57);
select * from elevi;
-- 2.
delimiter //
CREATE PROCEDURE p()
BEGIN
  SELECT COUNT(nume) FROM elevi WHERE profil='real' INTO @nr_elevi;
  if @nr_elevi>0 then
    SELECT * FROM elevi WHERE profil='real';
  else
    SELECT 'Nu exista elevi la profilul real';
  END if;  
END//
delimiter ;
CALL p();
-- 3.
SELECT avg(media) FROM elevi where clasa='12E';
