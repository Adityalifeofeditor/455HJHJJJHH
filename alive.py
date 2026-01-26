import os
import aiohttp
import asyncio

# Get environment variables
url = os.environ.get("url", "https://repo_name.onrender.com")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

async def main():
    # Use a single session for all requests for better performance.
    # aiohttp.ClientSession manages a connection pool internally.
    async with aiohttp.ClientSession() as session:
        # Set the Telegram webhook once at the start.
        if url and BOT_TOKEN:
            # Format the webhook URL using an f-string for clarity.
            web_link = f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook?url={url}"
            try:
                # Asynchronously perform the GET request.
                # 'async with' ensures the response is properly closed.
                async with session.get(web_link) as response:
                    print(f"Webhook Set Status Code: {response.status}")
            except aiohttp.ClientError as err:
                # Catch potential client errors (e.g., DNS, connection issues).
                print(f"An error occurred while setting webhook: {err}")
            except Exception as err:
                print(f"An unexpected error occurred: {err}")

        # Continuously ping the application URL to keep it alive.
        while True:
            try:
                # Asynchronously perform the GET request.
                async with session.get(url) as response:
                    print(f"Keep-Alive Ping Status Code: {response.status}")
            except aiohttp.ClientError as err:
                # Catch potential client errors during the keep-alive ping.
                print(f"An error occurred during keep-alive ping: {err}")
            except Exception as err:
                print(f"An unexpected error occurred: {err}")

            # Use asyncio.sleep for non-blocking delay in an async function.
            # This allows other async tasks to run during the wait.
            await asyncio.sleep(600)  # Wait for 10 minutes.

if __name__ == "__main__":
    # Run the main asynchronous function.
    # asyncio.run() creates and manages the event loop.
    if url:
        asyncio.run(main())
    else:
        print("URL environment variable not set. Exiting.")
