CREATE TABLE users(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role VARCHAR(20) NOT NULL CHECK(role IN ('member','librarian')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE authors(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    bio TEXT
);

CREATE TABLE categories(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL
);


CREATE TABLE books(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    isbn VARCHAR(20) UNIQUE NOT NULL,
    title VARCHAR(255) NOT NULL,
    author_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    total_copies INTEGER NOT NULL
        CHECK(total_copies>=0),
    available_copies INTEGER NOT NULL
        CHECK(available_copies>=0),
    CONSTRAINT fk_books_author 
        FOREIGN KEY(author_id)
        REFERENCES authors(id),
    CONSTRAINT fk_books_category
        FOREIGN KEY(category_id)
        REFERENCES categories(id),
    CONSTRAINT chk_available_copies
        CHECK(available_copies<=total_copies)
);


CREATE TABLE borrow_records(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    book_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    borrowed_on DATE NOT NULL,
    due_on DATE NOT NULL,
    returned_on DATE,
    fine NUMERIC(10,2) NOT NULL DEFAULT 0.00
        CHECK(fine>=0),
    CONSTRAINT fk_borrow_records_book
        FOREIGN KEY(book_id)
        REFERENCES books(id),
    CONSTRAINT fk_borrow_records_user
        FOREIGN KEY(user_id)
        REFERENCES users(id),
    CONSTRAINT chk_due_date
        CHECK (due_on >= borrowed_on),
    CONSTRAINT chk_return_date
        CHECK (returned_on IS NULL OR returned_on >= borrowed_on)
    
);


CREATE INDEX idx_books_title ON books(title);   
