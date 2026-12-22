-- Laboratorio B (Master-Master). En B: usuario para que A lea el binlog de B
CREATE USER 'repl'@'172.30.0.10' IDENTIFIED BY 'Repl_Lab_2026!';
GRANT REPLICATION SLAVE ON *.* TO 'repl'@'172.30.0.10';
