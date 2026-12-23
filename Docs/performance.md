
# BookNest – Database Performance Optimization

## 1. Objective

The objective of this task was to improve database query performance by:

- Creating and verifying database indexes.
- Investigating the N+1 query problem.
- Implementing eager loading using SQLAlchemy.
- Comparing query execution plans using EXPLAIN ANALYZE.

---

## 2. Database Indexing

The books table uses the following indexes:

| Column | Index | Purpose |
|---|---|---|
| title | idx_books_title | Improves title-based searching |
| isbn | Unique index | Enforces ISBN uniqueness and supports ISBN lookups |

The ISBN unique constraint automatically creates a unique index in PostgreSQL.

### Index verification

```sql
SELECT indexname, indexdef
FROM pg_indexes
WHERE schemaname = 'public'
AND tablename = 'books'
ORDER BY indexname;
```

---

## 3. N+1 Query Problem

### What is N+1?

The N+1 problem occurs when an application executes:

- One query to retrieve a collection of records.
- Additional queries for related records, individually.

For example, retrieving 10 books and then accessing each book's author and category without eager loading could cause additional queries.

### Solution: Eager Loading

BookNest uses SQLAlchemy's `selectinload()`:

```python
books = (
    query
    .options(
        selectinload(Book.author),
        selectinload(Book.category)
    )
    .offset(offset)
    .limit(size)
    .all()
)
```

This loads the books first, then loads their related authors and categories in batches.

The number of relationship-loading queries does not grow one-by-one with the number of books.

### API response

The BookResponse schema returns:

- Book information.
- Author summary (id and name).
- Category summary (id and name).

This allows the frontend to display related information without making separate requests for every book.

---

## 4. EXPLAIN ANALYZE Comparison

The following measurements were recorded during the initial investigation.

| Measurement | Before | After |
|---|---:|---:|
| Planning Time | 0.240 ms | 3.240 ms |
| Execution Time | 0.082 ms | 0.299 ms |
| Rows returned | 10 | 10 |

### Observations

- The initial query retrieved only book information.
- The modified query retrieved book information along with author and category details.
- The modified query used joins and additional index scans.
- The modified query required more processing because it retrieved additional relationship data.
- These queries were not equivalent, so their execution times cannot be used as a fair performance comparison.

Therefore, the EXPLAIN ANALYZE results are documented for query-plan investigation, not as proof of execution-time improvement.

### Eager Loading Verification

Tested GET /books/ with two page sizes.

| Measurement | Page Size 10 | Page Size 50 |
|---|---:|---:|
| Authentication query | 1 | 1 |
| Count query | 1 | 1 |
| Books query | 1 | 1 |
| Authors query | 1 | 1 |
| Categories query | 1 | 1 |
| Total SELECT queries | 5 | 5 |

Both requests executed five SELECT queries.

These queries included:

- 1 authentication user query.
- 1 pagination count query.
- 1 books retrieval query.
- 1 authors retrieval query.
- 1 categories retrieval query.

Excluding authentication and pagination, three SELECT queries
were used to retrieve books and their related information.

The author and category relationships were loaded using
selectinload(), which fetched related records using IN queries.

This avoids executing separate relationship queries for
each individual book.

In this test, both page sizes required the same number of
SELECT queries for the tested dataset.

Result: N+1 query problem addressed through eager loading.
---

## 5. Conclusion

BookNest now uses:

- Database indexes for frequently queried columns.
- Eager loading with `selectinload()` for book-author and book-category relationships.
- Nested response schemas to return related information efficiently.
- Pagination to limit the number of books retrieved per request.

These changes improve the API's query design and avoid unnecessary per-book relationship queries.

Further performance comparisons should use equivalent queries, identical datasets, and consistent database conditions.
