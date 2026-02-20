import httpx
import asyncio


class HTTPClient:

    def __init__(

        self,
        threads=10,
        rate_limit=0,
        verify=True

    ):

        # concurrency limiter

        self.semaphore = asyncio.Semaphore(

            threads

        )

        self.rate_limit = rate_limit

        # async HTTP client

        self.client = httpx.AsyncClient(

            follow_redirects=True,
            timeout=15,
            verify=verify

        )

    async def fetch(

        self,
        url: str

    ):

        async with self.semaphore:

            # retry twice

            for attempt in range(2):

                try:

                    response = await self.client.get(

                        url

                    )

                    # optional delay

                    if self.rate_limit > 0:

                        await asyncio.sleep(

                            self.rate_limit

                        )

                    return response.text

                except Exception:

                    # silent retry failure
                    await asyncio.sleep(

                        0.5

                    )

        # if failed twice

        return ""

    async def close(

        self

    ):

        await self.client.aclose()

