import json
from bilibili_api import video,sync

async def main() -> None:
  v = video.Video(bvid="BV1S66jBhEik")
  info = await v.get_info()
  json_data = json.dumps(info, ensure_ascii=False, indent=4)
  with open("video_info.json", "w", encoding="utf-8") as f:
    json.dump(info, f, ensure_ascii=False, indent=4)

sync(main())