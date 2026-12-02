from scrapling.spiders import Spider, Response
from scrapling.fetchers import FetcherSession


class MySpider(Spider):
    name = "contents"
    start_urls = ["https://quotes.com/"]

    def configure_sessions(self, manager):
        manager.add("http", FetcherSession())

    async def parse(self, response: Response):
        for quote in response.css(".quote"):
            yield {"text": quote.css(".text::text").get(),
                "author": quote.css(".author::text").get(),
            }


result = MySpider().start()

print(f"Quotes collected: {len(result.items)}")
result.items.to_json("content.json")