import discord
import asyncio
from thetadata_api import get_latest_plot


intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents, proxy="127.0.0.1:7890")


# 当客户端准备好后调用的事件处理函数
@client.event
async def on_ready():
    print('Bot已登录')

    # 启动一个无限循环任务，每分钟发送一次消息
    while True:
        # 发送消息到指定频道
        channel = client.get_channel(1265849635273183264)  # 替换为你要发送消息的频道ID
        symbol1 = "spxw"
        symbol2 = "spy"
        get_latest_plot(symbol1, symbol2)
        await channel.send(file=discord.File('./images/spxw-spy.png'))
        # 等待60秒
        # await asyncio.sleep(5)

# 运行discord客户端
client.run('MTI1ODQ0OTQwMzE5MTIzMDU5Ng.GRY35Y.EOoajDbDacOUbFbG-qP86JmCCxY47pR490rT7A')  # 替换为你的Bot令牌
