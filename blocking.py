import asyncio
import requests
from my_url import my_url


async def ticker():
    i = 0
    while True:
        print(f"[ticker] tick {i}")
        i += 1
        await asyncio.sleep(1)


async def blocking_request():
    print(f"[request] starting slow request {my_url()}")
    response = requests.get(my_url())
    print("[request] finished slow request", response.status_code)


async def main():
    asyncio.create_task(ticker())
    await blocking_request()


asyncio.run(main())
