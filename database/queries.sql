-- 1. Books per category

SELECT
    categories.name,
    COUNT(books.id) AS total_books
FROM categories
LEFT JOIN books ON categories.id = books.category_id
GROUP BY categories.id, categories.name;


-- 2. Members with overdue books

SELECT
    users.name,
    books.title,
    borrow_records.due_on
FROM users
JOIN borrow_records ON users.id = borrow_records.user_id
JOIN books ON borrow_records.book_id = books.id
WHERE borrow_records.due_on < CURRENT_DATE
AND borrow_records.returned_on IS NULL;


-- 3. Most borrowed book

SELECT
    books.title,
    COUNT(borrow_records.id) AS total_borrowings
FROM books
JOIN borrow_records ON books.id = borrow_records.book_id
GROUP BY books.id, books.title
ORDER BY total_borrowings DESC
LIMIT 1;


-- 4. Books never borrowed

SELECT
    books.id,
    books.title,
    books.isbn
FROM books
LEFT JOIN borrow_records ON books.id = borrow_records.book_id
WHERE borrow_records.id IS NULL;


-- 5. Total fines collected this month

SELECT
    COALESCE(SUM(fine), 0) AS total_fines
FROM borrow_records
WHERE returned_on >= DATE_TRUNC('month', CURRENT_DATE)
AND returned_on < DATE_TRUNC('month', CURRENT_DATE) + INTERVAL '1 month';


-- 6. List all books with their author names

SELECT
    books.title,
    books.isbn,
    authors.name AS author_name
FROM books
JOIN authors ON books.author_id = authors.id;


-- 7. Members who borrowed at least one book

SELECT DISTINCT
    users.id,
    users.name,
    users.email
FROM users
JOIN borrow_records ON users.id = borrow_records.user_id
WHERE users.role = 'member';


-- 8. List all currently available books

SELECT
    title,
    isbn,
    available_copies
FROM books
WHERE available_copies > 0;


-- 9. Total books borrowed by each member

SELECT
    users.name,
    COUNT(borrow_records.id) AS total_borrowings
FROM users
LEFT JOIN borrow_records ON users.id = borrow_records.user_id
WHERE users.role = 'member'
GROUP BY users.id, users.name;


-- 10. Books with low availability

SELECT
    title,
    total_copies,
    available_copies
FROM books
WHERE available_copies <= 2;