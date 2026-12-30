from users import add_user, connect, find_user


def make():
    conn = connect()
    add_user(conn, "Alice", "alice@example.com")
    add_user(conn, "Bob", "bob@example.com")
    return conn


def test_ids():
    conn = connect()
    assert add_user(conn, "Alice", "a@example.com") == 1
    assert add_user(conn, "Bob", "b@example.com") == 2


def test_find_exact():
    assert find_user(make(), "Alice")[1] == "Alice"


def test_missing():
    assert find_user(make(), "Nobody") is None


def test_email():
    assert find_user(make(), "Bob")[2] == "bob@example.com"
