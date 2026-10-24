import xml.etree.ElementTree as ET
from xml.dom import minidom

books = [{'title': 'Мастер и маргарита', 'author': 'Булгакова', 'year': '1967'},
         {'title': 'Преступление и наказание', 'author': 'Достовский', 'year': '1990'},
         {'title': '1984', 'author': 'Оуэлл', 'year': '1949'},
         ]

root =  ET.Element('library')

for book_data in books:

    book = ET.SubElement(root, 'book', year=str(book_data['year']))

    title = ET.SubElement(book, 'title')
    title.text = book_data['title']

    author = ET.SubElement(book, 'author')
    author.text = book_data['author']

xml_string = ET.tostring(root, encoding='unicode')
parser_xml = minidom.parseString(xml_string)
pretty_xml = parser_xml.toprettyxml(indent="    ")

if pretty_xml.startswith('<?xml') :
    pretty_xml = pretty_xml.split('\n', 1)[1]

with open('books.xml', 'w', encoding='utf8') as f:
    f.write(pretty_xml)

print('Файл books.xml успешно создан')

tree = ET.parse('books.xml')
read_root = tree.getroot()

for book in read_root.findall('book'):

    year = book.get('year')

    title = book.find('title').text
    author = book.find('author')

    print(f'{year} - {title} ({author})')


