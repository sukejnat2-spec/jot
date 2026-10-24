import pytest
from book_parser.parser import parse_price, parse_product, ParseError
from tracker import find_triggered


def test_find_triggered():
    test_subs = [
        {'title': 'Книга 1 (цна упала)', 'current_price': 333, "desired_price": 777},
        {'title': 'Книга 2 (цна упала)', 'current_price': 444, "desired_price": 888},
        {'title': 'Книга 3 (цна упала)', 'current_price': 555, "desired_price": 999},
        {'title': 'Книга 4 (цна упала)', 'current_price': 666, "desired_price": 1000},
    ]

    result = find_triggered(test_subs)
    assert result == test_subs

# def test_parse_price_invalid():
#     with pytest.raises(ParseError):
#         parse_price("192 4")
#
#
# def test_parse_price_valid():
#     with pytest.raises(ParseError):
#         parse_product("<html></html>")
#
#
# @pytest.mark.parametrize("raw_price", ["51.77", "$ 51.77", "$51.77"])
# def test_parse_price_no_price(raw_price):
#     assert parse_price(raw_price) == 51.77
#