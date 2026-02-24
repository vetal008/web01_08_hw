import json
import os
import sys
import time

import pika

from models import Message

hw_queue = 'hw_queue'
hw_exchange = 'hw_exchange'


def main():
    credentials = pika.PlainCredentials(username='guest', password='guest')

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host='localhost',
            port=5672,
            credentials=credentials
        )
    )
    channel = connection.channel()

    channel.queue_declare(queue=hw_queue, durable=True)

    def callback(ch, method, properties, body):
        message = json.loads(body.decode())
        print(message['message_id'])
        Message.objects(id=message['message_id']).update(message_sent=True)
        print(f" [x] Received {message}")
        time.sleep(0.2)
        print(f" [x] Completed {method.delivery_tag} job")
        ch.basic_ack(delivery_tag=method.delivery_tag)

    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue=hw_queue, on_message_callback=callback)

    print(' [*] Waiting for messages. To exit press CTRL+C')
    channel.start_consuming()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('Interrupted')
        try:
            sys.exit(0)
        except SystemExit:
            os._exit(0)
