import os
import json
import time
import httpx
import asyncio
from datetime import datetime,timedelta

from cumView import cumView
from cred import cred
from bilibili_api import search, sync, video, video_zone,ResponseCodeException

keywords = ["庄方宜",
"M3",
"阿达希尔",
"阿列什",
"埃特拉",
"艾尔黛拉",
"艾维文娜",
"安德烈",
"安塔尔",
"别礼",
"陈千语",
"大潘",
"菲奥娜",
"管理员",
"弧光",
"洁尔佩塔",
"骏卫",
"卡契尔",
"莱万汀",
"莱西娅",
"狼卫",
"黎风",
"洛茜",
"弭弗",
"聂菲斯",
"佩丽卡",
"秦茳尺",
"秋栗",
"赛希",
"塔塔",
"汤汤",
"伊冯",
"萤石",
"余烬",
"终末地大山",
"昼雪"]

max_retries = 30

target_data_str = "2026-01-22"
target_data = datetime.strptime(target_data_str, "%Y-%m-%d") 
today_data_str = datetime.now().strftime("%Y-%m-%d")

def get_days_diff(past_date):
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    diff = today - past_date
    return diff.days

async def get_video_list_api(keyword,page,start_data_str,end_data_str):
  for attempt in range(max_retries):
    try:
      res = await search.search_by_type(
        keyword,
        search_type=search.SearchObjectType.VIDEO,
        order_type=search.OrderVideo.PUBDATE,
        # video_zone_type=zoneType,
        order_sort=0,
        page=page,
        time_start=start_data_str,
        time_end=end_data_str
      )
      return res
    except (httpx.ConnectError, httpx.RemoteProtocolError,ResponseCodeException,Exception) as e:
      if attempt < max_retries - 1:
        wait_time = min(2**(attempt+1),64)
        print(f"连接失败: {e}, 正在进行第 {attempt + 2} 次链接，等待 {wait_time}s...")
        await asyncio.sleep(wait_time)
      else:
        print(f"达到最大链接{max_retries},任务失败")
        return None

async def get_video_list(IDdictionary,keyword,st_data,ed_data):
  sleepTimes = 0
  sameTime = 0
  for i in range(24):
    res = await get_video_list_api(keyword,i+1,st_data,ed_data)
    if (res == None):
      return IDdictionary,None
    if "result" not in res:
      break
    for result in res["result"]:
      if sameTime >= 5:
        return IDdictionary,sleepTimes
      id = str(result["id"])
      if id in IDdictionary:
        sameTime += 1
      else:
        sameTime = 0
        IDdictionary[id] = -1
    await asyncio.sleep(0.2)
    sleepTimes += 1
  return IDdictionary,sleepTimes

def saveJson(path,name):
  with open(path, "w", encoding="utf-8") as f:
    json.dump(name, f, indent=4, ensure_ascii=False)

async def mainTask(keyword):
  if not os.path.exists("character"):
    os.makedirs("character")
  dirPath = os.path.join("character", keyword)
  if not os.path.exists(dirPath):
    os.makedirs(dirPath)
  dictionPath = os.path.join("character",keyword,"IDdictionary.json")
  if os.path.exists(dictionPath):
    try:
      with open(dictionPath, "r", encoding="utf-8") as f:
        IDdictionary = json.load(f)
    except json.decoder.JSONDecodeError:
      IDdictionary = {}
      saveJson(dictionPath,IDdictionary)
  else:
      IDdictionary = {}
      saveJson(dictionPath,IDdictionary)

  days = get_days_diff(target_data)
  for i in range(days):
    day = i +1
    start_data = target_data + timedelta(days=i)
    start_data_str = start_data.strftime("%Y-%m-%d")
    end_data = target_data + timedelta(days=i+1)
    end_data_str = end_data.strftime("%Y-%m-%d")
    IDdictionary,sleepTimes = await get_video_list(IDdictionary,keyword,start_data_str,end_data_str)
    saveJson(dictionPath,IDdictionary)
    print(f"[{keyword}][{end_data_str}]总获取{len(IDdictionary)}个视频")
    await asyncio.sleep(max(0, 1 -sleepTimes*0.2))

MAX_CONCURRENT_TASKS = 2

async def bounded(semaphore, kw):
  async with semaphore:
    print(f"开始处理[{kw}]")
    await mainTask(kw)

async def main():
  semaphore = asyncio.Semaphore(MAX_CONCURRENT_TASKS)
  tasks = [bounded(semaphore, kw) for kw in keywords]
  await asyncio.gather(*tasks)

asyncio.run(main())