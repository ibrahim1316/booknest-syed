def test_books_without_token(client):

    response = client.get("/books/")

    assert response.status_code == 401


def test_member_cannot_create_book(
    client,
    member_headers,
    book_payload
):

    response = client.post(
        "/books/",
        json=book_payload,
        headers=member_headers
    )

    assert response.status_code == 403


def test_librarian_can_create_book(
    client,
    librarian_headers,
    book_payload
):

    response = client.post(
        "/books/",
        json=book_payload,
        headers=librarian_headers
    )

    assert response.status_code == 201


def test_member_cannot_update_book(
    client,
    member_headers,
    created_book
):

    response = client.patch(
        f"/books/{created_book['id']}",
        json={"title": "Unauthorized Update"},
        headers=member_headers
    )

    assert response.status_code == 403


def test_member_cannot_delete_book(
    client,
    member_headers,
    created_book
):

    response = client.delete(
        f"/books/{created_book['id']}",
        headers=member_headers
    )

    assert response.status_code == 403