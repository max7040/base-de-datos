-- En A: usuario que usará B para leer el binlog de A (solo desde la IP de B)
CREATE USER 'repl'@'172.30.0.11' IDENTIFIED BY 'Repl_Lab_2026!';
GRANT REPLICATION SLAVE ON *.* TO 'repl'@'172.30.0.11';
