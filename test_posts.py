import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def check_post_fields(post):
    """Проверка ключевых полей одного поста"""
    required_keys = {"userId", "id", "title", "body"}
    assert set(post.keys()).issuperset(required_keys), f"Недостающие ключи в посте: {post}"
    assert isinstance(post["id"], int) and post["id"] >= 0
    assert isinstance(post["userId"], int) and post["userId"] >= 0
    assert isinstance(post["title"], str) and len(post["title"].strip()) > 0
    assert isinstance(post["body"], str) and len(post["body"].strip()) > 0

def test_get_posts(session):
    start_time = time.time()
    response = session.get(f"{BASE_URL}/posts")
    duration_ms = (time.time() - start_time) * 1000

    # Проверка статус-кода и времени
    assert response.status_code == 200
    assert duration_ms < 600, f"Слишком долгий ответ: {duration_ms} мс"

    # Проверка структуры JSON
    posts = response.json()
    assert isinstance(posts, list) and len(posts) > 0
    for post in posts:
        check_post_fields(post)

def test_create_post(session):
    new_post = {
        "title": "Мой тестовый заголовок",
        "body": "Содержимое поста для проверки",
        "userId": 1
    }

    start_time = time.time()
    resp = session.post(f"{BASE_URL}/posts", json=new_post)
    duration_ms = (time.time() - start_time) * 1000

    assert resp.status_code == 201
    assert duration_ms < 800, f"Ответ занял слишком много времени: {duration_ms} мс"

    post = resp.json()
    check_post_fields(post)

def test_update_post():
    updated_post = {
        "id": 1,
        "title": "Обновлённый заголовок",
        "body": "Обновлённое содержимое",
        "userId": 1
    }

    resp = requests.put(f"{BASE_URL}/posts/1", json=updated_post)
    assert resp.status_code == 200
    assert resp.elapsed.total_seconds() < 1, "Ответ слишком медленный"

    post = resp.json()
    check_post_fields(post)
