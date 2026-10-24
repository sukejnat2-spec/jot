import requests
from bs4 import BeautifulSoup
import re

# from deep_translator import GoogleTranslator


class ParseError(Exception):
    pass


def fetch_html(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    response.encoding = "utf-8"
    return response.text


def parse_price(text: str) -> float:
    cleaned = re.sub(r"[^\d.]", "", text)
    if not cleaned:
        raise ParseError(f"Не удалось извлечь число из строкицены: {text}")
    return float(cleaned)


def parse_product(html):
    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.find("h3")
    if title_tag is None:
        raise ParseError("Названиетовара (тег h3) не найдено")
    link = title_tag.find("a")
    if link is None:
        raise ParseError("Заголовке нет сылки")
    title = link.get("title")

    price_tag = soup.find("p", class_="price_color")
    if price_tag is None:
        raise ParseError("Цена товарар не найдено")
    price = parse_price(price_tag.get_text(strip=True))

    return title, price


if __name__ == "__main__":
    book_url = "https://books.toscrape.com/"
    try:
        page_html = fetch_html(book_url)
        product_title, product_price = parse_product(page_html)
        print(f"Название (EN): {product_title}")
        print(f"Цена: {product_price}")
    except requests.RequestException as e:
        print(f"Ошибка при загрузк страницы: {e}")
    except ParseError as e:
        print(f"Ошибка парсинга: {e}")
