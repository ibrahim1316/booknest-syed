def test_books_cache_miss(client, member_headers):

    response = client.get(
        "/books/",
        headers=member_headers
    )

    assert response.status_code == 200
    assert response.headers["X-Cache"] == "MISS"


def test_books_cache_hit(client, member_headers):

    first_response = client.get(
        "/books/",
        headers=member_headers
    )

    second_response = client.get(
        "/books/",
        headers=member_headers
    )

    assert first_response.headers["X-Cache"] == "MISS"
    assert second_response.headers["X-Cache"] == "HIT"


def test_cache_invalidated_after_book_creation(
    client,
    member_headers,
    librarian_headers,
    book_payload
):

    first_response = client.get(
        "/books/",
        headers=member_headers
    )

    assert first_response.headers["X-Cache"] == "MISS"

    client.get(
        "/books/",
        headers=member_headers
    )

    create_response = client.post(
        "/books/",
        json=book_payload,
        headers=librarian_headers
    )

    assert create_response.status_code == 201

    next_response = client.get(
        "/books/",
        headers=member_headers
    )

    assert next_response.headers["X-Cache"] == "MISS"
    assert next_response.json()["total"] == 1