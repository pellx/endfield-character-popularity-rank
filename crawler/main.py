import os
import json
import time
import httpx
import asyncio
from datetime import datetime

from cumView import cumView
from cred import cred
from bilibili_api import search, sync, video, video_zone,ResponseCodeException

# time_start = time_str
# time_end = time_str
# zoneType = video_zone.VideoZoneTypes.GAME
orderType   = search.OrderVideo.PUBDATE
searchType  = search.SearchObjectType.VIDEO
keywords = ["原神", "鸣潮", "终末地"]
zmdCharacter = [""]
dictionList = {}
max_retries = 20
time_str = datetime.now().strftime("%Y-%m-%d")
timeT = 1500
timeGap = 15
timeRange = timeT // timeGap
IsFirst = {}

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

async def get_video_list(IDdictionary,IDdictionaryInfo,keyword):
  sleepTimes = 0
  lastTime = IDdictionaryInfo["lastTime"]
  for i in range(24):
    res = await get_video_list_api(keyword,i+1)
    if (res == None):
      return IDdictionary,IDdictionaryInfo,None
    for result in res["result"]:
      pubdate = result["pubdate"]
      id = result["id"]
      if (pubdate <= IDdictionaryInfo["lastTime"]):
        IDdictionaryInfo["lastTime"] = lastTime
        return IDdictionary,IDdictionaryInfo,sleepTimes
      else:
        IDdictionary[id] = -1
        if (pubdate > lastTime):
          lastTime = pubdate
    await asyncio.sleep(0.2)
    sleepTimes += 1
  IDdictionaryInfo["lastTime"] = lastTime
  return IDdictionary,IDdictionaryInfo,sleepTimes

async def mainTask(keyword):
  timeD = datetime.now().strftime("%Y-%m-%d")
  # 打开关键词对应的IDdictionary
  dictionPath = os.path.join(timeD,keyword,"IDdictionary.json")
  dictionInfoPath = os.path.join(timeD,keyword,"IDdictionaryInfo.json")
  with open(dictionPath, "r", encoding="utf-8") as f:
    idD = json.load(f)
  with open(dictionInfoPath, "r", encoding="utf-8") as f:
    idDinf = json.load(f)
  totalVideo = len(idD)
  
  # 重复查询
  for i in range(timeRange):
    # 跨天检测
    if (datetime.now().strftime("%Y-%m-%d") != timeD):
      print(f"[{timeD}]视频统计已完成，最晚发布视频时间戳为:{idD['lastTime']}")
      return True,timeD
    # 获得查询内容
    idD,idDinf,sleepTimes = await get_video_list(idD,idDinf,keyword)
    if sleepTimes == None:
      print(f'任务"{keyword}"异常，已停止')
      return False,timeD
    # 初始化idDictionary防止过多的首次查询结果污染数据
    if i == 0 and IsFirst[keyword]:
      idD = {}
    # 计算新增数量
    addVideo = 0 if i == 0 else len(idD)- totalVideo
    totalVideo = len(idD)
    if idDinf["lastTime"] not in idDinf:
      idDinf[idDinf["lastTime"]] = (totalVideo,addVideo)
    print(f"[{keyword}][{idDinf['lastTime']}]\n已重复{i+1}次,目标{timeRange}次,还有{(timeRange-i-1)*timeGap}分钟结束\n总视频量:{totalVideo},本轮新增:{addVideo}")
    # 保存本次查询内容
    with open(dictionPath, "w", encoding="utf-8") as f:
      json.dump(idD, f, indent=4, ensure_ascii=False)
    with open(dictionInfoPath, "w", encoding="utf-8") as f:
      json.dump(idDinf, f, indent=4, ensure_ascii=False)
    # 查询间隙
    await asyncio.sleep(max(0, 60 * timeGap - sleepTimes*0.2))
  print(f"[{timeD}]视频统计已完成，最晚发布视频时间戳为:{idDinf['lastTime']}")
  return True,timeD

async def task_wrapper(kw):
  while True:
    init(kw)  
    res,taskTime = await asyncio.create_task(mainTask(kw))
    if res == True:
      asyncio.create_task(cumView(taskTime))
    else:
      break

async def main():
  tasks = [asyncio.create_task(task_wrapper(kw)) for kw in keywords]
  await asyncio.gather(*tasks)

def saveJson(path,name):
  with open(path, "w", encoding="utf-8") as f:
    json.dump(name, f, indent=4, ensure_ascii=False)

def init(keyword):
  global IsFirst
  global time_str
  time_str = datetime.now().strftime("%Y-%m-%d")

  if not os.path.exists(time_str):
    os.makedirs(time_str)
  IsFirst[keyword] = False
  dirPath = os.path.join(time_str, keyword)
  if not os.path.exists(dirPath):
    os.makedirs(dirPath)
  dictionPath = os.path.join(time_str,keyword,"IDdictionary.json")      
  dictionInfoPath = os.path.join(time_str,keyword,"IDdictionaryInfo.json")      

  if os.path.exists(dictionInfoPath):  
    try:
      with open(dictionInfoPath, "r", encoding="utf-8") as f:
        D = json.load(f)
        IsFirst[keyword] = False
    except json.decoder.JSONDecodeError:
      D = {"lastTime":0}
      IsFirst[keyword] = True
      saveJson(dictionInfoPath,D)
  else:
    D = {"lastTime":0}
    IsFirst[keyword] = True
    saveJson(dictionInfoPath,D)

  if os.path.exists(dictionPath):  
    try:
      with open(dictionPath, "r", encoding="utf-8") as f:
        D = json.load(f)
    except json.decoder.JSONDecodeError:
      D = {}
      saveJson(dictionPath,D)
  else:
    D = {}
    saveJson(dictionPath,D)

sync(main())