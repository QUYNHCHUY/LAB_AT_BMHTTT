
import asyncio
import getpass
from telegram import Bot
from telegram.error import TelegramError


async def main():
    print("======================================")
    print("       LAB 6 - GET CHAT ID")
    print("======================================")

    token = getpass.getpass("Bot token (hidden): ")

    try:
        async with Bot(token=token) as bot:
            bot_info = await bot.get_me()

            print("\nBot username:", bot_info.username)
            print("Dang cho tin nhan /start hoac /id...")
            print("Hay dam bao ban da gui /start cho bot.")

            updates = await bot.get_updates(
                timeout=20,
                allowed_updates=["message"]
            )

            found = False

            for update in updates:
                message = update.message

                if message is None:
                    continue

                if message.text in ["/start", "/id"]:
                    chat = message.chat

                    print("\nUsername bot:", bot_info.username)
                    print("Type:", chat.type)
                    print("Chat ID:", chat.id)

                    found = True
                    break

            if not found:
                print("\nChua tim thay /start hoac /id.")
                print("Hay gui lai lenh va chay chuong trinh.")

    except TelegramError as error:
        print("\n[LOI]", error)


if __name__ == "__main__":
    asyncio.run(main())
