import traceback

import discord
import asyncio
from thetadata_api import get_latest_plot, generate_words


intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


# 当客户端准备好后调用的事件处理函数
@client.event
async def on_ready():
    print('Bot已登录')

    # 启动一个无限循环任务，每分钟发送一次消息
    while True:
        # 发送消息到指定频道
        channel = client.get_channel(1274388140760760331)  # 替换为你要发送消息的频道ID
        symbol = "meta"
        try:
            symbol_latest_support, data_source = get_latest_plot(symbol)
            content = generate_words(symbol_latest_support, symbol)
            if data_source == 1:
                # await channel.send(file=discord.File('./images/meta.png'))
                # await channel.send(content)
                await channel.send(file=discord.File('./images/meta.png'), content=content)

        except Exception as e:
            tb = traceback.extract_tb(e.__traceback__)
            filename, line_number, function_name, text = tb[-1]
            print(f"An error occurred: {e}")
            print(
                f"Error in file: {filename}, line number: {line_number}, function name: {function_name}, code line: {text}")
        # 等待60秒
        # await asyncio.sleep(5)

# 运行discord客户端
# client.run('MTI1ODQ0OTQwMzE5MTIzMDU5Ng.GRY35Y.EOoajDbDacOUbFbG-qP86JmCCxY47pR490rT7A')  # 替换为你的Bot令牌
client.run('MTI4MTA2ODc0NzI3MjIyNDgxOA.GNadjY.VfVJX05OjBD96Fk-M65b7ZhAFMhQd-Zd3Lsf_g')