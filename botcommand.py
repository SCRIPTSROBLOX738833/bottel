from info import *

def my_comd(m):
    if m.text == "/ban":
        if m.reply_to_message:  # اتأكد إن فيه رسالة مترد عليها
            Bnn = bot.ban_chat_member(m.chat.id, m.reply_to_message.from_user.id)
            bot.send_message(m.chat.id, "تم الطرد")
        else:
            bot.send_message(m.chat.id, "اعمل رد على رسالة الشخص اللي عايز تطرده")