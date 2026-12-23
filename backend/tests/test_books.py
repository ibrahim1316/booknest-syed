def test_create_book(client, librarian_headers, book_payload):

    response = client.post(
        "/books/",
        json=book_payload,
        headers=librarian_headers
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Test Book"
    assert data["isbn"] == "0000000019"
    assert data["available_copies"] == 5


def test_get_all_books(client, member_headers, created_book):

    response = client.get(
        "/books/",
        headers=member_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 1
    assert len(data["items"]) == 1
    assert data["items"][0]["title"] == "Test Book"


def test_get_book_by_id(client, member_headers, created_book):

    book_id = created_book["id"]

    response = client.get(
        f"/books/{book_id}",
        headers=member_headers
    )

    assert response.status_code == 200
    assert response.json()["id"] == book_id


def test_get_nonexistent_book(client, member_headers):

    response = client.get(
        "/books/999999",
        headers=member_headers
    )

    assert response.status_code == 404


def test_update_book(client, librarian_headers, created_book):

    book_id = created_book["id"]

    response = client.patch(
        f"/books/{book_id}",
        json={"title": "Updated Test Book"},
        headers=librarian_headers
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Test Book"


def test_delete_book(client, librarian_headers, created_book):

    book_id = created_book["id"]

    response = client.delete(
        f"/books/{book_id}",
        headers=librarian_headers
    )

    assert response.status_code == 204

    get_response = client.get(
        f"/books/{book_id}",
        headers={
            "Authorization": librarian_headers["Authorization"]
        }
    )

    assert get_response.status_code == 404


def test_create_duplicate_isbn(
    client,
    librarian_headers,
    book_payload
):

    first_response = client.post(
        "/books/",
        json=book_payload,
        headers=librarian_headers
    )

    second_response = client.post(
        "/books/",
        json=book_payload,
        headers=librarian_headers
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409