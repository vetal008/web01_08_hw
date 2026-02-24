import json

import faker
import pika

from models import Message

fake = faker.Faker('uk-UA')

hw_queue = 'hw_queue'
hw_exchange = 'hw_exchange'

credentials = pika.PlainCredentials(username='guest', password='guest')

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='localhost',
        port=5672,
        credentials=credentials
    )
)
channel = connection.channel()

channel.exchange_declare(exchange=hw_exchange, exchange_type='direct')
channel.queue_declare(queue=hw_queue, durable=True)  # збереження на випадок перезапуску
channel.queue_bind(exchange=hw_exchange, queue=hw_queue)


def message_adder(num: int):
    for i in range(num):
        try:
            message = Message(
                fullname=fake.full_name(),
                email=fake.email(),
            )
            message.save()
            channel.basic_publish(
                exchange=hw_exchange,
                routing_key=hw_queue,
                body=json.dumps({'message_id': str(message.id)}))
            print(f" [x] Sent to {message.fullname}")
        except Exception as e:
            print(f'Message adder error: {e}')


if __name__ == '__main__':
    message_adder(5)
