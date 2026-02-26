import asyncio

async def fetch_data(id, s):
    await asyncio.sleep(s)
    return f"data_for_{id}, fetched with {s}"

async def main():
    asyncio.gather(
        fetch_data(1, 2),
        fetch_data(2, 1)
    )