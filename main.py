from telethon import TelegramClient
import asyncio

api_id = 22650631  # твой api_id с my.telegram.org
api_hash = 'f95bbdf1d7c96cda4add8b5e75b817a8'

client = TelegramClient('my_session', api_id, api_hash)

# список уроков
lessons = [19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36]

async def main():
    bot = await client.get_entity('qosylsai_bot')

    for lesson in lessons:
        print(f'=== Урок {lesson} ===')

        # шаг 1: открываем меню
        await client.send_message(bot, '/sat_menu')
        await asyncio.sleep(8)

        

        # шаг 3: отправляем номер урока
        await client.send_message(bot, str(lesson))
        await asyncio.sleep(20)


with client:
    client.loop.run_until_complete(main())