# Async Programming in Python

Asynchronous programming with asyncio allows concurrent I/O operations.

## Event Loop

The event loop is the core of asyncio. It schedules and runs async tasks.

```python
import asyncio

async def main():
    print("Hello")
    await asyncio.sleep(1)
    print("World")

asyncio.run(main())
```

## Async/Await Keywords

- `async def` defines a coroutine
- `await` suspends execution until the awaited coroutine completes
- `asyncio.gather()` runs multiple coroutines concurrently

## Common Pitfalls

1. Forgetting to `await` a coroutine — it returns a coroutine object, not the result
2. Blocking the event loop with synchronous I/O (use `run_in_executor`)
3. Creating too many tasks — use `asyncio.Semaphore` to limit concurrency

## Example: Fetching URLs

```python
import asyncio
import aiohttp

async def fetch(session, url):
    async with session.get(url) as resp:
        return await resp.text()

async def fetch_all(urls):
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in urls]
        return await asyncio.gather(*tasks)
```
