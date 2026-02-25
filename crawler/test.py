import os
import json
import time
import asyncio
from bilibili_api import video,sync,ResponseCodeException
from datetime import datetime

async def getVidoData(aid):
  aidint = int(aid)
  try:
    v = video.Video(aid=aidint)
    info = await v.get_info()
    return info
  except ResponseCodeException as e:
    print(f"视频 {aidint} 无法访问: {e}")
    return None
  except Exception as e:
    print(f"视频 {aidint} 捕获时发生意外错误: {e}")
    return None
async def main():
  info = await getVidoData(115971868070365)
  print(info)

asyncio.run(main())