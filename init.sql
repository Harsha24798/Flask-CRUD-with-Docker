CREATE TABLE todos (
    id SERIAL PRIMARY KEY,
    title Text NOT NULL,
    description TEXT,
    done BOOLEAN DEFAULT FALSE
);
