from telethon import TelegramClient, events
import asyncio

# YOUR API DETAILS
import os

api_id = int(os.getenv("20118460"))
api_hash = os.getenv("5c318a84f37fc5586d4963bf537ff92b")

# CHANNEL IDS
SOURCE_CHANNEL = -1003928594011
DESTINATION_CHANNEL = -1003959113485

client = TelegramClient("forwarder_session", api_id, api_hash)

@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def handler(event):
    print(f"New message received: {event.id}")

    # Wait 7 minutes
    await asyncio.sleep(420)

    try:
        await client.forward_messages(
            DESTINATION_CHANNEL,
            event.message
        )

        print(f"Forwarded message {event.id}")

    except Exception as e:
        print("Error:", e)

print("Forward bot started...")

client.start()
client.run_until_disconnected()