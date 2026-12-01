-- CREATE DATABASE IF NOT EXISTS registar_python
-- use registar_python

-- CREATE TABLE usuarios(
--     id_usuario int(25) auto_increment not null,
--     nombre      varchar(100),
--     apellidos   varchar(255),
--     email       varchar(255) not null,
--     numeroID   int(200),
--     password    varchar(255) not null,
--     fecha       date not null,
--     idRol_FK    int(25) not null,
--     idcargo_FK   int(25) not null,
--     CONSTRAINT pk_usuarios PRIMARY KEY(id),
--     CONSTRAINT uq_email UNIQUE(email),
--     CONSTRAINT fk_usuarios_rol FOREIGN KEY(idRol_FK) REFERENCES rol(id),
--     CONSTRAINT fk_usuarios_cargo FOREIGN KEY(idcargo_FK) REFERENCES Cargos(id)
-- ) ENGINE=InnoDb;

-- CREATE TABLE rol(
--     id_rol int(25) auto_increment not null,
--     nombre rol   varchar(200),
--     CONSTRAINT pk_rol PRIMARY KEY(id)
-- )ENGINE=InnoDb;

-- CREATE TABLE condicion(
--     id_condicion int(25) auto_increment not null,
--     nombreCondicion  varchar(200),
--     descripcion      varchar(250),
--     CONSTRAINT pk_condicion PRIMARY KEY(id),
--     CONSTRAINT uq_nombreCondiccion UNIQUE(nombreCondiccion)
-- )ENGINE=InnoDb;

-- CREATE TABLE evidencias(
--     id_evidencia int(25) auto_increment not null,
--     nombre_evidencia  varchar(200),
--     idCondicion_FK  varchar(250),
--     CONSTRAINT pk_evidencias PRIMARY KEY(id),
--     CONSTRAINT fk_evidencias_condicion FOREIGN KEY(idCondicion_FK) REFERENCES condicion(id)
-- )ENGINE=InnoDb;

-- CREATE TABLE areas(
--     id_areas int(25) auto_increment not null,
--     nombreArea   varchar(200),
--     idCentros_fk  varchar(250),
--     CONSTRAINT pk_areas PRIMARY KEY(id),
--     CONSTRAINT fk_areas_centros FOREIGN KEY(idCentros_fk) REFERENCES centros(id)
-- )ENGINE=InnoDb;

-- CREATE TABLE centros(
--     id_centros int(25) auto_increment not null,
--     nombre_centro  varchar(200),
--     direccion    varchar(250),
--     telefono     varchar(200),
--     CONSTRAINT pk_centros PRIMARY KEY(id)
-- )ENGINE=InnoDb;

-- CREATE TABLE regional(
--     id_regional int(25) auto_increment not null,
--     nombre_regional  varchar(200),
--     idCentros_FK  varchar(250), 
--     CONSTRAINT pk_regional PRIMARY KEY(id),
--     CONSTRAINT fk_regional_centros FOREIGN KEY(idCentros_FK) REFERENCES centros(id)
-- )ENGINE=InnoDb;

-- CREATE TABLE Cargos(
--     id_cargos int(25) auto_increment not null,
--     nombreCargo  varchar(200),
--     CONSTRAINT pk_cargos PRIMARY KEY(id)
-- )ENGINE=InnoDb;

-- CREATE TABLE programas(
--     id_programas int(25) auto_increment not null,
--     nombrePrograma  varchar(200),
--     nivel          varchar(200),
--     modalidad     varchar(200),
--     duracion     int(200),
--     idArea_FK  varchar(250),
--     CONSTRAINT pk_programas PRIMARY KEY(id),
--     CONSTRAINT fk_programas_areas FOREIGN KEY(idArea_FK) REFERENCES areas(id)    
-- )ENGINE=InnoDb;

-- CREATE TABLE evaluacio(
--     id_evaluacion int(25) auto_increment not null,
--     nombreEvaluacion  varchar(200),
--     fechaInicio  date,
--     fechaFin     date,
--     id_evidencia  varchar(250),
--     CONSTRAINT pk_evaluaciones PRIMARY KEY(id),
--     CONSTRAINT fk_evaluaciones_evidencias FOREIGN KEY(id_evidencia) REFERENCES evidencias(id)
-- )ENGINE=InnoDb;

-- CREATE TABLE resultado_final(
--     id_resultado int(25) auto_increment not null,
--     puntaje_total int(200),
--     porcentaje_total    int(250),
--     id_evaluacion_FK  varchar(250),
--     CONSTRAINT pk_resultado PRIMARY KEY(id),
--     CONSTRAINT fk_resultado_evaluacion FOREIGN KEY(id_evaluacion_FK) REFERENCES evaluacio(id)
-- )ENGINE=InnoDb;


-- CREATE TABLE asignacion(
--     id_asignacion int(25) auto_increment not null,
--     fechaRegistroAsignacion  date,
--     fecha_Inicio  date,
--     fecha_Fin     date,
--     id_usuario_FK  varchar(250),
--     id_evidencia  varchar(250),
--     CONSTRAINT pk_asignacion PRIMARY KEY(id),
--     CONSTRAINT fk_asignacion_usuario FOREIGN KEY(id_usuario_FK) REFERENCES usuarios(id),
--     CONSTRAINT fk_asignacion_evidencia FOREIGN KEY(id_evidencia) REFERENCES evidencias(id)
-- )ENGINE=InnoDb;