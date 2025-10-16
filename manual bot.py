import traceback

import discord
import asyncio
from thetadata_gloden_api import get_latest_plot, generate_words


intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print('Bot has connected to Discord!')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.channel.id == 1262678466101510156:  # Replace with your channel ID
        content = message.content.lower().strip()
        if content.startswith('show@'):
            symbol = content[len('show@'):].strip()
            print("show:", symbol)
            await message.channel.send("Processing '"+symbol+"', please wait a moment.")
            if symbol:
                try:
                    symbol_latest_support , data_source = get_latest_plot(symbol)
                    content = generate_words(symbol_latest_support, symbol)
                    # await message.channel.send(file=discord.File(f'./images/{symbol}-manual.png'))
                    # await message.channel.send(content)
                    await message.channel.send(file=discord.File(f'./images/{symbol}-manual.png'), content=content)
                except Exception as e:
                    tb = traceback.extract_tb(e.__traceback__)
                    filename, line_number, function_name, text = tb[-1]
                    print(f"An error occurred: {e}")
                    print(
                        f"Error in file: {filename}, line number: {line_number}, function name: {function_name}, code line: {text}")

# 运行discord客户端
# client.run('MTI1ODQ0OTQwMzE5MTIzMDU5Ng.GRY35Y.EOoajDbDacOUbFbG-qP86JmCCxY47pR490rT7A')  # 替换为你的Bot令牌
client.run('MTI4MTA3MDQ5NTg5NDIxMjY2OQ.GLCU9F.FrZ21NlnmZXqX_O1EaJ7NaRUBdGQ7yhvccMwak')
