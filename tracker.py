import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from book_parser.parser import fetch_html, parse_product, ParseError
import logging

logging.basicConfig(
    filename='tracker.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

DB_PATH = 'database.db'

def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec= 'seconds')


@contextmanager
def db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
# В этом функции мы создали четыре таблицы для телеграм ботов, для сайта, для хранения мешь памяти
def init_db():
    with db() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                username TEXT,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT,
                title TEXT,
                current_price REAL,
                update_at TEXT
            );

            CREATE TABLE IF NOT EXISTS subscriptions (
                user_id INTEGER NOT NULL,
                product_id INTEGER NOT NULL,
                desired_price REAL NOT NULL,
                notified INTEGER DEFAULT 0,
                PRIMARY KEY (user_id, product_id),
                FOREIGN KEY (user_id) REFERENCES users(telegram_id)
                    ON DELETE CASCADE,
                FOREIGN KEY (product_id) REFERENCES products(id)
                    ON DELETE CASCADE 
            );
            
            CREATE TABLE IF NOT EXISTS price_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            price REAL NOT NULL,
            checked_at TEXT NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products(id)
                ON DELETE CASCADE
            ); 
        """)
def add_price_point(product_id, price):
    with db() as conn:
        conn.execute(
            "INSERT INTO price_history (product_id, price) VALUES (?, ?)",
      (product_id, price, now())
        )

        conn.execute(
            "UPDATE products SET current_price = ?, update_at = ? WHERE id = ?",
            (price, now(), product_id)
        )

def get_user_subscriptions():
    query = """
        SELECT
            s.id AS subscription_id,
            p.id AS product_id,
            p.title,
            p.url,
            s.desired_price,
            p.current_price,
            p.update_at
        FROM subscriptions s
        JOIN products p ON s.product_id = p.id
        ORDER BY s.id DESC
    """
    with db() as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.execute(query)
        return [dict(row) for row in cursor.fetchall()]

def find_triggered(subscriptions: list) -> list:
    triggered = []
    for sub in subscriptions:
        if sub['current_price']  is not None and sub['current_price'] <= sub['desired_price']:
            triggered.append(sub)

    return triggered

def get_all_products():
    with db() as conn:
        return conn.execute("""
               SELECT url, id from products
               """).fetchall()

def check_all_products():
    products = get_all_products()
    for url, product_id in products:
        try:
            html = fetch_html(url)
            price = parse_product(html)
            add_price_point(product_id, price)
            logging.info(f'Проверил товар {product_id}')
        except ParseError as e:
            logging.error(f'Не смог распрастить товар {product_id}: {e}')
        except Exception as e:
            logging.error(f'Ошибка при проверки товара {product_id}: {e}')
    subscriptions = get_user_subscriptions(1)
    find_triggered(subscriptions)

def add_user(telegram_id: int, username: str | None) -> None:
    with db() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO users (telegram_id, username, created_at) "
            "VALUES (?, ?, ?)",
            (telegram_id, username, now()))

def track_product(url: str, user_id: int, desired_price: float) -> None:
    init_db()
    html = fetch_html(url)
    title, price = parse_product(html)
    product_id = add_product(url, title, price)
    add_subscription(user_id, product_id, desired_price)

def add_product(url: str, title: str, price: float) -> int:
    with db() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO products (url, title, current_price, update_at) "
            "VALUES (?, ?, ?, ?)",
            (url, title, price, now())
        )
        row = conn.execute(
            "SELECT id FROM products WHERE url = ?", (url,)
        ).fetchone()
        return row[0]

def add_subscription(user_id: int, product_id: int, desired_price: float) -> None:
        with db() as conn:
            conn.execute(
                """
                INSERT INTO subscriptions (user_id, product_id, desired_price) 
                VALUES (?, ?, ?)
                ON CONFLICT (user_id, product_id) 
                DO UPDATE SET desired_price = excluded.desired_price
                """,
                (user_id, product_id, desired_price)
            )



def is_user_registered(telegram_id: int) -> bool:
    with db() as conn:
        row = conn.execute(
            "SELECT 1 FROM users WHERE telegram_id = ?",
        ).fetchone()
    return row is not None


if __name__ == '__main__':
    init_db()
    add_user(1, 'test_user')
    track_product(
        'https://books.toscrape.com/',
        1,
        15.0
    )
    import sqlite3
    conn = sqlite3.connect(DB_PATH)
    print(conn.execute("SELECT * FROM products").fetchall())
    print(conn.execute("SELECT * FROM subscriptions").fetchall())