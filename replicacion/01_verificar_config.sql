-- Ejecutar en A y en B
SELECT VERSION();
SELECT @@server_id, @@log_bin, @@binlog_format,
       @@gtid_mode, @@enforce_gtid_consistency,
       @@log_replica_updates, @@server_uuid;
