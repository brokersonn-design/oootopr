from bot_core import bot

chat_id = 271147369

with open("video2.MP4", "rb") as video:
    msg = bot.send_video(chat_id, video)

print(msg.video.file_id)
