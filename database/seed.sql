INSERT INTO authors (name ,bio)
VALUES
('Robert Martin','Software engineer and author'),
('J.K. Rowling','Fiction author'),
('James Clear','Self-help author');


INSERT INTO categories (name)
VALUES
('Programming'),
('Fiction'),
('Self Development');


INSERT INTO users (name , email,password_hash , role)
VALUES
('ibrahim','ibrahim@gmail.com','hash_001','member'),
('irfan','irfan@gmail.com','hash_002','member'),
('admin','admin@gmail.com','hash_003','librarian');


INSERT INTO books 
(isbn , title , author_id , category_id , total_copies , available_copies)
VALUES
('0306406152','Clean Code',1,1,5,5),
('080442957X','Harry Potter',2,2,10,10),
('123456789X','Atomic Habits',3,3,8,8);


INSERT INTO borrow_records
(book_id,user_id,borrowed_on,due_on,returned_on,fine)
VALUES
(1,1,'2026-12-01', '2026-12-15', NULL, 0.00),
(2,2, '2026-12-02', '2026-12-16', '2026-12-10', 0.00);


