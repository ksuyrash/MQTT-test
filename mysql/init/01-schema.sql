
USE iot;

CREATE TABLE IF NOT EXISTS measurements (

measured_at DATETIME PRIMARY KEY,

random_value TINYINT UNSIGNED NOT NULL,

CHECK (random_value <= 100)

);

