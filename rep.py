from info import *
from btns import *
list_btn=types.InlineKeyboardMarkup()
b1 = types.InlineKeyboardButton(text="Delta", callback_data="sc")
b2 = types.InlineKeyboardButton(text="Test", callback_data="tst")
list_btn.add(b1)
list_btn.add(b2)
def reply_func(m):
    if m.text == "اهلا":
        bot.reply_to(m, f"اهلا {m.from_user.first_name}")
    elif m.text == "test":
       bot.reply_to(m, "اهلا")
    elif m.text=="القوائم":
       bot.reply_to(m,"scipts",reply_markup=list_btn)