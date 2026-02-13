from bilibili_api import emoji, sync, Credential, Picture
from cred import cred
import os

EMOJI_NAME = "魔法少女的魔女审判"

async def main():
  if not os.path.exists(EMOJI_NAME):
    os.makedirs(EMOJI_NAME)

  emojis = await emoji.get_all_emoji(credential=cred)
  for pkg in emojis["all_packages"]:
    if pkg["text"] == EMOJI_NAME:
      detail = await emoji.get_emoji_detail(int(pkg["id"]))
      for emj in detail["packages"][0]["emote"]:
        url = emj["url"].split("@")[0]
        file_path = os.path.join(EMOJI_NAME, f'{emj["text"]}.png')
        (await Picture.load_url(url)).to_file(file_path)
      return

sync(main())