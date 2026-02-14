import os
import json
import time
import asyncio
import fnmatch
from bilibili_api import video,sync,ResponseCodeException
from datetime import datetime

keywords = ["埃特拉", 
"陈千语", 
"管理员", 
"黎风", 
"萤石", 
"佩丽卡", 
"狼卫", 
"伊冯", 
"大潘", 
"艾维文娜", 
"莱万汀", 
"别礼", 
"秋栗", 
"弧光", 
"阿列什", 
"骏卫", 
"卡契尔", 
"昼雪", 
"余烬", 
"安塔尔", 
"赛希", 
"洁尔佩塔", 
"艾尔黛拉", 
"M3", 
"安德烈", 
"菲奥娜", 
"终末地大山", 
"莱西娅",
"秦茳尺", 
"塔塔", 
"汤汤", 
"庄方宜", 
"聂菲斯", 
"阿达希尔", 
"弭弗"]

rank = {}
save = os.path.join("character","rank.json")

async def getDataFromJson(json_url):
  with open(json_url, 'r', encoding='utf-8') as f:
    data = json.load(f)
  return data

async def openAndRank(keyword):
  charDIr = os.path.join("character",keyword)
  files = os.listdir(charDIr)
  suitfiles = [f for f in files if fnmatch.fnmatch(f, '*allData.json')]
  if len(suitfiles) == 0:
    return
  jsonUrl = os.path.join(charDIr,suitfiles[0])
  dic = await getDataFromJson(jsonUrl)
  rank[keyword] = dic

def saveJson(path,name):
  with open(path, "w", encoding="utf-8") as f:
    json.dump(name, f, indent=4, ensure_ascii=False)

async def main():
  for kw in keywords:
    await openAndRank(kw)
  rank_temp = sorted(rank.items(), key=lambda x: x[1]['allView'], reverse=True)
  saveJson(save,rank_temp) 


asyncio.run(main())