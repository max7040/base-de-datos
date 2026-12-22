-- En B: indicar quién es la fuente y arrancar los hilos de replicación
CHANGE REPLICATION SOURCE TO
  SOURCE_HOST = '172.30.0.10',
  SOURCE_PORT = 3306,
  SOURCE_USER = 'repl',
  SOURCE_PASSWORD = 'Repl_Lab_2026!',
  SOURCE_AUTO_POSITION = 1,
  GET_SOURCE_PUBLIC_KEY = 1;
START REPLICA;
