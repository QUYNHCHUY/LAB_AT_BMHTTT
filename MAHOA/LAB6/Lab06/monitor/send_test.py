
import asyncio
import getpass
from telegram import Bot
from telegram.error import TelegramError


async def main():
    print("======================================")
    print("       LAB 6 - SEND TEST MESSAGE")
    print("======================================")

    token = getpass.getpass("Bot token (hidden): ")
    chat_id = input("Chat ID: ").strip()

    try:
        async with Bot(token=token) as bot:
            message = await bot.send_message(
                chat_id=int(chat_id),
                text="Lab 6 | Tin nhan thu nghiem"
            )

            print("\nGui tin nhan thanh cong!")
            print("Message ID:", message.message_id)

    except TelegramError as error:
        print("\n[LOI]", type(error).__name__)

    except ValueError:
        print("\n[LOI] Chat ID phai la so.")


if __name__ == "__main__":
    asyncio.run(main())
