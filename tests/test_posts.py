import pytest
from sqlalchemy import select

from backend.app.auth.security import hash_password
from backend.app.models import Post, User


@pytest.mark.parametrize(
    ("username", "expected_status"),
    [(None, 401), ("reader", 403), ("author", 201)],
    ids=["guest", "reader", "author"],
)
def test_publish_post_permissions(client, db_session, username, expected_status):
    password = "publisher-password"
    password_hash = hash_password(password)
    for account_id, name in ((1, "author"), (2, "reader")):
        db_session.add(
            User(
                id=account_id,
                username=name,
                email=f"{name}@example.com",
                password_hash=password_hash,
            )
        )
    db_session.flush()

    origin = "https://testserver"
    headers = {}
    if username is not None:
        login = client.post(
            f"{origin}/users/login",
            json={"username": username, "password": password},
        )
        assert login.status_code == 200
        headers["X-CSRF-TOKEN"] = client.cookies["csrf_access_token"]

    title = "Publication permissions"
    response = client.post(
        f"{origin}/posts",
        json={"title": title, "content": "Test publication"},
        headers=headers,
    )

    assert response.status_code == expected_status
    posts = db_session.scalars(select(Post).where(Post.title == title)).all()
    if expected_status == 201:
        assert [post.author_id for post in posts] == [1]
        assert response.json()["author_id"] == 1
    else:
        assert posts == []
