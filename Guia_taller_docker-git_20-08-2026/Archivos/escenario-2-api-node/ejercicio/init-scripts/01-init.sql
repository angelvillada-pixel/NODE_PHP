CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO usuarios (nombre, email) VALUES
  ('Angel Villada', 'angel.villada@sena.edu.co'),
  ('Richar Bentacur', 'richar.bentacur@sena.edu.co')
ON CONFLICT (email) DO NOTHING;
