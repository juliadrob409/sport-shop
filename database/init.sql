
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    description TEXT
);

INSERT OR IGNORE INTO products (id, name, price, description) VALUES
(1, 'Баскетбольный мяч', 2500, 'Мяч для тренировок и игр'),
(2, 'Гантели', 3200, 'Набор для домашних тренировок'),
(3, 'Кроссовки', 5900, 'Обувь для бега'),
(4, 'Коврик для фитнеса', 1400, 'Для йоги и занятий дома');
