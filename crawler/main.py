import os
import json
import time
from datetime import datetime

from cred import cred
from bilibili_api import search, sync, video, video_zone

keyword     = "终末地"
time_str    = datetime.now().strftime("%Y-%m-%d")
print(time_str)
# time_start = time_str
# time_end = time_str
# zoneType = video_zone.VideoZoneTypes.GAME
orderType   = search.OrderVideo.PUBDATE
searchType  = search.SearchObjectType.VIDEO
IDdictionary_path = os.path.join(keyword, 'IDdictionary.json')

timeT = 1440
timeGap = 15
timeRange = timeT // timeGap


async def get_video_list_api(keyword,page):
  # print(f"调试信息: keyword={keyword}, page={page}, zone={zoneType}")
  res = await search.search_by_type(
    keyword,
    search_type=searchType,
    order_type=orderType,
    # video_zone_type=zoneType,
    order_sort=0,
    page=page,
    # time_start=time_start,
    # time_end=time_end
  )
  return res

async def get_video_list(IDdictionary,keyword):
  sleepTimes = 0
  for i in range(24):
    res = await get_video_list_api(keyword,i+1)
    if (i == 1):
      lastTimeID = res["result"][0]["id"]
      print(f"lastTimeID:{lastTimeID}")

    for result in res["result"]:
      id = result["id"]
      if (id < IDdictionary["lastTimeID"]):
        return IDdictionary
      else:
        IDdictionary[id] = -1
    time.sleep(0.2)
    sleepTimes += 1
  IDdictionary["lastTimeID"] = lastTimeID
  return IDdictionary,sleepTimes

async def main():
  if not os.path.exists(keyword):
    os.makedirs(keyword)
  if os.path.exists(IDdictionary_path):  
    try:
      with open(IDdictionary_path, "r", encoding="utf-8") as f:
        IDdictionary = json.load(f)    
    except json.decoder.JSONDecodeError:
      IDdictionary = {"lastTimeID":0}      
  else:
    IDdictionary = {"lastTimeID":0}

  for i in range(timeRange):
    IDdictionary,sleepTimes = await get_video_list(IDdictionary,keyword)
    with open(IDdictionary_path, "w", encoding="utf-8") as f:
      json.dump(IDdictionary, f, indent=4, ensure_ascii=False)
    addVideo = len(IDdictionary) - 1 if i == 0 else len(IDdictionary) - 1 - totalVideo
    totalVideo = len(IDdictionary) - 1
    print(f"已重复{i+1}次,目标{timeRange}次,还有{(timeRange-i-1)*timeGap}分钟结束\n总视频量:{totalVideo},本轮新增:{addVideo}")
    time.sleep(60 * timeGap - sleepTimes*0.2)

sync(main())

