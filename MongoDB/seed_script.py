import json

from mongoengine.errors import NotUniqueError

from models import *

if __name__ == '__main__':
    with open('authors.json', encoding='utf-8', ) as fd:
        data = json.load(fd)
        for elem in data:
            try:
                author = Author(
                    author_fullname=elem.get('fullname'),
                    born_date=elem.get('born_date'),
                    born_location=elem.get('born_location'),
                    description=elem.get('description')
                )
                author.save()
            except NotUniqueError:
                print(f'Author already exists: {elem.get('fullname')}')

    with open('quotes.json', encoding='utf-8', ) as fd:
        data = json.load(fd)
        for elem in data:
            author, *_ = Author.objects(author_fullname=elem.get('author'))
            quote = Quote(
                author=author,
                tags=elem.get('tags'),
                quote=elem.get('quote')
            )
            quote.save()
