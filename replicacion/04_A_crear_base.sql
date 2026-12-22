-- En A (la replicación ya debe estar activa)
CREATE DATABASE universidad;
USE universidad;

CREATE TABLE estudiante (
    id_estudiante INT AUTO_INCREMENT PRIMARY KEY,
    dni CHAR(8) NOT NULL UNIQUE,
    nombres VARCHAR(100) NOT NULL,
    carrera VARCHAR(100) NOT NULL,
    estado ENUM('ACTIVO', 'INACTIVO') NOT NULL DEFAULT 'ACTIVO'
) ENGINE=InnoDB;

CREATE TABLE matricula (
    id_matricula INT AUTO_INCREMENT PRIMARY KEY,
    id_estudiante INT NOT NULL,
    periodo VARCHAR(10) NOT NULL,
    fecha_matricula DATE NOT NULL,
    estado ENUM('VIGENTE', 'RETIRADO') NOT NULL DEFAULT 'VIGENTE',
    CONSTRAINT fk_matricula_estudiante
      FOREIGN KEY (id_estudiante)
      REFERENCES estudiante(id_estudiante)
) ENGINE=InnoDB;
