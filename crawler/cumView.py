import os
import json
import time
import asyncio
from bilibili_api import video,sync,ResponseCodeException
from datetime import datetime

stats_map = {
    "view": "allView",
    "danmaku": "allDanmaku",
    "reply": "allReply",
    "favorite": "allFavorite",
    "coin": "allCoin",
    "share": "allShare",
    "like": "allLike"
}
rate_map = {
    "danmakuRate": "allDanmaku",
    "replyRate": "allReply",
    "favoriteRate": "allFavorite",
    "coinRate": "allCoin",
    "shareRate": "allShare",
    "likeRate": "allLike"
}

today = '2026-02-12'
time_now = datetime.now().strftime("%Y%m%d%H%M")
all_data_json = f"{time_now}allData.json"
keywords = ["原神", "鸣潮", "终末地"]

async def getDataFromJson(json_url):
  with open(json_url, 'r', encoding='utf-8') as f:
    data = json.load(f)
  return data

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

async def mainTask(keyword,today):
  print(f"开始处理[{keyword}]")
  video_list_json_url = os.path.join(today, keyword, 'IDdictionary.json')
  all_data_json_url = os.path.join(today, keyword, all_data_json)
  videoList = await getDataFromJson(video_list_json_url)

  all_data = {}
  for a,b in stats_map.items():
    all_data[b] = 0

  videoNum = 0
  for video in list(videoList.keys()):
    videoNum += 1
    if (videoNum % 20) == 0:
      print(f"[{keyword}]:已处理{videoNum}个视频")
    await asyncio.sleep(0.4)
    if (videoList[video] == -1):
      info = await getVidoData(video)
      if info == None:
        videoList[video] = None
        continue
      stat_data = info["stat"]
      videoList[video] = {}
      for a,b in stats_map.items():
        videoList[video][a] = stat_data[a]
        all_data[b] = stat_data[a] + all_data.get(b, 0)

  for a,b in rate_map.items():
    all_data[a] = all_data[b] / (all_data["allView"]+1)

  with open(all_data_json_url, "w", encoding="utf-8") as f:
    json.dump(all_data, f, indent=4, ensure_ascii=False)
  with open(video_list_json_url, "w", encoding="utf-8") as f:
    json.dump(videoList, f, indent=4, ensure_ascii=False)
  print(f"{keyword}done")

async def cumView(today):
  tasks = [mainTask(kw,today) for kw in keywords]
  await asyncio.gather(*tasks)