CREATE TABLE IF NOT EXISTS posts (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL
);

INSERT INTO posts (title, content) VALUES
(
    'Pierwsze ogłoszenie',
    'Witaj na naszej tablicy ogłoszeń!'
),
(
    'Przykładowy wpis',
    'To jest przykładowa treść ogłoszenia.'
);
