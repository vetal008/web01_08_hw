from tkinter.constants import CASCADE
from bson import json_util
from mongoengine import connect, Document, StringField, ReferenceField, ListField

connect(
    db='homework',
    host='mongodb://localhost:27017'
)


class Author(Document):
    author_fullname = StringField(max_length=50, unique=True)
    born_date = StringField(max_length=50)
    born_location = StringField(max_lengt=50)
    description = StringField()
    meta = {'collection': 'authors'}


class Quote(Document):
    author = ReferenceField(Author, reverse_delete_rule=CASCADE)
    tags = ListField(StringField(max_length=50))
    quote = StringField(max_length=300)
    meta = {'collection': 'quotes'}

    def to_json(self, *args, **kwargs):
        data = self.to_json(*args, **kwargs)
        data['author'] = self.author.author_fullname
        return json_util.dumps(data, ensure_ascii=False)