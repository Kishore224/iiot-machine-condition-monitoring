CREATE TABLE machine_data (
  id INT AUTO_INCREMENT PRIMARY KEY,
  timestamp DATETIME,
  machine_id VARCHAR(10),
  temperature FLOAT,
  vibration FLOAT,
  rpm INT,
  current FLOAT,
  voltage FLOAT,
  energy_kwh FLOAT,
  status VARCHAR(50),
  alert VARCHAR(100)
);