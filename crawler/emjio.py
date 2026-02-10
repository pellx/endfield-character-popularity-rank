from bilibili_api import emoji, sync, Credential, Picture
import os

EMOJI_NAME = "mygo"

async def main():
  credential = Credential(
    sessdata="127b4b7e%2C1786264349%2Cee5a1%2A22CjAha-Qhl9Jgri5aEMtSAof5LausnzUbtDrh0CXn87wE7W01A2J3XxV5eJd9qL5Up38SVmVWQzRDWjc5cWpLUlVia2U0U0FDcVVTQmJnSTZYU0F2NzRYMllKalA2dHhzSFZxYVdyTFRYZUYxX0c5U0xaUWtSOEJHaWtSckp5c1c4V0ZWaldYVWtBIIEC",
    bili_jct="e603cf21ffe2961b111db6c766b9debc",
  )
  if not os.path.exists(EMOJI_NAME):
    os.makedirs(EMOJI_NAME)

  emojis = await emoji.get_all_emoji(credential=credential)
  for pkg in emojis["all_packages"]:
    if pkg["text"] == EMOJI_NAME:
      detail = await emoji.get_emoji_detail(int(pkg["id"]))
      for emj in detail["packages"][0]["emote"]:
        url = emj["url"].split("@")[0]
        file_path = os.path.join(EMOJI_NAME, f'{emj["text"]}.png')
        (await Picture.load_url(url)).to_file(file_path)
      return

sync(main())