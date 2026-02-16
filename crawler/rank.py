import os
import json
import time
import asyncio
import fnmatch
from bilibili_api import video,sync,ResponseCodeException
from datetime import datetime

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
  jsonUrl = os.path.join(charDIr,suitfiles[len(suitfiles)-1])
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