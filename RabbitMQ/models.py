from mongoengine import connect, Document, StringField, BooleanField

connect(
    db='homework',
    host='mongodb://localhost:27017'
)


class Message(Document):
    fullname = StringField(max_lengt=100)
    email = StringField(max_lengt=50)
    message_sent = BooleanField(default=False)
    meta = {'collection': 'second_part'}