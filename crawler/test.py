import asyncio
import json
from bilibili_api import video

async def main() -> None:
  v = video.Video(bvid="BV1uv411q7Mv")
  info = await v.get_info()
  json_data = json.dumps(info, ensure_ascii=False, indent=4)
  print(json_data)
  with open("video_info.json", "w", encoding="utf-8") as f:
    json.dump(info, f, ensure_ascii=False, indent=4)

asyncio.run(main())