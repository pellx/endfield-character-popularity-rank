import os
import json
import time
import httpx
import asyncio
from datetime import datetime

from cred import cred
from bilibili_api import search, sync, video, video_zone,ResponseCodeException

# time_start = time_str
# time_end = time_str
# zoneType = video_zone.VideoZoneTypes.GAME
orderType   = search.OrderVideo.PUBDATE
searchType  = search.SearchObjectType.VIDEO
keywords = ["原神", "鸣潮", "终末地"]
dictionList = {}
max_retries = 20
time_str    = datetime.now().strftime("%Y-%m-%d")
timeT = 360
timeGap = 15
timeRange = timeT // timeGap
IsFrist= {}
for ky in keywords:
  IsFrist[ky] = False

async def get_video_list_api(keyword,page):
  # print(f"调试信息: keyword={keyword}, page={page}, zone={zoneType}")
  for attempt in range(max_retries):
    try:
      res = await search.search_by_type(
        keyword,
        search_type=searchType,
        order_type=orderType,
        # video_zone_type=zoneType,
        order_sort=0,
        page=page,
        # time_start=time_start,
        # qtime_end=time_end
      )
      return res
    except (httpx.ConnectError, httpx.RemoteProtocolError,ResponseCodeException,Exception) as e:
      if attempt < max_retries - 1:
        wait_time = min(2**(attempt+1),32)
        print(f"连接失败: {e}, 正在进行第 {attempt + 2} 次链接，等待 {wait_time}s...")
        await asyncio.sleep(wait_time)
      else:
        print(f"达到最大链接{max_retries},任务失败")
        return None

async def get_video_list(IDdictionary,keyword):
  sleepTimes = 0
  lastTime = IDdictionary["lastTime"]
  for i in range(24):
    res = await get_video_list_api(keyword,i+1)
    if (res == None):
      return IDdictionary,None
    for result in res["result"]:
      pubdate = result["pubdate"]
      id = result["id"]
      if (pubdate <= IDdictionary["lastTime"]):
        IDdictionary["lastTime"] = lastTime
        return IDdictionary,sleepTimes
      else:
        IDdictionary[id] = -1
        if (pubdate > lastTime):
          lastTime = pubdate
    await asyncio.sleep(0.2)
    sleepTimes += 1
  IDdictionary["lastTime"] = lastTime
  return IDdictionary,sleepTimes

async def mainTask(keyword):
  dictionPath = os.path.join(time_str,keyword,"IDdictionary.json")
  with open(dictionPath, "r", encoding="utf-8") as f:
    IDdictionary = json.load(f)
  totalVideo = len(IDdictionary) - 1
  for i in range(timeRange):
    IDdictionary,sleepTimes = await get_video_list(IDdictionary,keyword)
    if sleepTimes == None:
      print(f'任务"{keyword}"异常，已停止')
      return
    if i == 0 and IsFrist[keyword]:
      IDdictionary = {"lastTime":IDdictionary["lastTime"]}
    with open(dictionPath, "w", encoding="utf-8") as f:
      json.dump(IDdictionary, f, indent=4, ensure_ascii=False)
    addVideo = len(IDdictionary) - 1 if i == 0 else len(IDdictionary) - 1 - totalVideo
    totalVideo = len(IDdictionary) - 1
    print(f"[{keyword}]\n已重复{i+1}次,目标{timeRange}次,还有{(timeRange-i-1)*timeGap}分钟结束\n总视频量:{totalVideo},本轮新增:{addVideo}")
    await asyncio.sleep(max(0, 60 * timeGap - sleepTimes*0.2))

async def main():
  init()
  tasks = [mainTask(kw) for kw in keywords]
  await asyncio.gather(*tasks)

def saveJson(path,name):
  with open(path, "w", encoding="utf-8") as f:
    json.dump(name, f, indent=4, ensure_ascii=False)

def init():
  global IsFrist
  if not os.path.exists(time_str):
    os.makedirs(time_str)
  for keyword in keywords:
    dirPath = os.path.join(time_str, keyword)
    if not os.path.exists(dirPath):
      os.makedirs(dirPath)
    dictionPath = os.path.join(time_str,keyword,"IDdictionary.json")      

    if os.path.exists(dictionPath):  
      try:
        with open(dictionPath, "r", encoding="utf-8") as f:
          IDdictionary = json.load(f)
          IsFrist[keyword] = False
      except json.decoder.JSONDecodeError:
        IDdictionary = {"lastTime":0}
        saveJson(dictionPath,IDdictionary)
        IsFrist[keyword] = True
    else:
      IDdictionary = {"lastTime":0}
      saveJson(dictionPath,IDdictionary)
      IsFrist[keyword] = True

sync(main())