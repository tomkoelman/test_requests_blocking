import asyncio
import aiohttp
from my_url import my_url


async def ticker():
    i = 0
    while True:
        print(f"[ticker] tick {i}")
        i += 1
        await asyncio.sleep(1)


async def async_request():
    print(f"[request] starting async request {my_url()}")
    async with aiohttp.ClientSession() as session:
        async with session.get(my_url()) as resp:
            await resp.text()
    print("[request] finished async request")


async def main():
    asyncio.create_task(ticker())
    await async_request()


asyncio.run(main())
