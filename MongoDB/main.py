import redis
from redis_lru import RedisLRU

from models import Author, Quote

client = redis.StrictRedis(host='localhost', port=6379, password=None)
cache = RedisLRU(client)


@cache
def find_by_tag(tag: str) -> list[str | None]:
    print(f'Finding by tag: {tag}')
    q = Quote.objects(tags__iregex=tag)
    return zip([obj.quote for obj in q], [obj.author.author_fullname for obj in q])


@cache
def find_by_author(author: str) -> list[str | None]:
    print(f'Finding by tag: {author}')
    auth = Author.objects(author_fullname__iregex=author)
    result = {}
    for a in auth:
        quotes = Quote.objects(author=a)
        result[a.author_fullname] = ([q.quote for q in quotes])
    return result


if __name__ == '__main__':
    print(*find_by_tag('le'), sep='\n')
    print(*find_by_tag('le'), sep='\n')

    print(find_by_author('mar'))
    print(find_by_author('ei'))
    quotes = Quote.objects().all()
    print([e.to_mongo() for e in quotes])
