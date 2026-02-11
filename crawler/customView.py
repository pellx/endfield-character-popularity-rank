import os
import json
import time
from bilibili_api import video,sync,ResponseCodeException

stats_map = {
    "view": "allView",
    "danmaku": "allDanmaku",
    "reply": "allReply",
    "favorite": "allFavorite",
    "coin": "allCoin",
    "share": "allShare",
    "like": "allLike"
}

video_list_json_url = os.path.join('原神', 'IDdictionary.json')
video_list_json_url1 = os.path.join('原神', 'IDdictionary1.json')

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

async def main():
  videoList = await getDataFromJson(video_list_json_url)

  for a,b in stats_map.items():
    videoList[b] = videoList.get(b, 0)

  for video in videoList:
    time.sleep(0.2)
    if (videoList[video] == -1):
      info = await getVidoData(video)
      if info == None:
        videoList[video] = None
        continue
      stat_data = info["stat"]
      videoList[video] = {}
      for a,b in stats_map.items():
        videoList[video][a] = stat_data[a]
        videoList[b] = stat_data[a] + videoList.get(b, 0)

  with open(video_list_json_url1, "w", encoding="utf-8") as f:
    json.dump(videoList, f, indent=4, ensure_ascii=False)
  print("done")
sync(main())