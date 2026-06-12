CREATE TABLE IF NOT EXISTS productos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio NUMERIC(10, 2) NOT NULL,
    stock INTEGER NOT NULL
);

INSERT INTO productos (nombre, precio, stock) VALUES
('Laptop Pro', 1200.50, 15),
('Mouse Inalámbrico', 25.00, 50),
('Teclado Mecánico', 85.00, 30),
('Monitor 24"', 150.00, 20),
('Auriculares Bluetooth', 60.00, 40);