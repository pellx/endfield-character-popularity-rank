import httpx as hx
import pandas as pd
from bilibili_api import search, sync, video

async def get_view(name):
  result = await search.search_by_type(
      keyword=name,
      search_type=search.SearchObjectType.VIDEO,
      page=1
  )
  total_view = 0
  for video in result['result']:
    total_view += video['play']
  return total_view

async def get_video(bvid):
  v = video.Video(bvid=bvid)
  info = await v.get_info()
  print(info)

get_video("BV1ktFZzJEyu")
