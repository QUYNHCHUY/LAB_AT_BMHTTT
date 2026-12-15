
import asyncio
import getpass
import psutil
from telegram import Bot
from telegram.error import TelegramError


async def main():
    print("======================================")
    print("       LAB 6 - SYSTEM MONITOR BOT")
    print("======================================")

    token = getpass.getpass("Bot token (hidden): ")
    chat_id = input("Chat ID: ").strip()

    try:
        chat_id = int(chat_id)
    except ValueError:
        print("[LOI] Chat ID phai la so.")
        return

    try:
        async with Bot(token=token) as bot:

            bot_info = await bot.get_me()
            print("\nBot username:", bot_info.username)

            for sample in range(1, 4):

                # Do CPU va RAM tai thoi diem gui
                cpu = psutil.cpu_percent(interval=1)
                ram = psutil.virtual_memory().percent

                # Tao noi dung tin nhan
                message = (
                    f"Lab 6 | Sample {sample}\n"
                    f"CPU: {cpu}%\n"
                    f"RAM: {ram}%"
                )

                print("\n" + message)

                # Gui tin nhan den Telegram
                await bot.send_message(
                    chat_id=chat_id,
                    text=message
                )

                print(f"Sent: Sample {sample}")

                # Cho 60 giay giua hai lan gui
                if sample < 3:
                    print("Waiting 60 seconds...")
                    await asyncio.sleep(60)

            print("\nDa gui hoan tat 3 mau.")

    except TelegramError as error:
        print("\n[LOI]", type(error).__name__)


if __name__ == "__main__":
    asyncio.run(main())
