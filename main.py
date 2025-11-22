from info import *
from botcommand import *
from rep import *

bot.message_handler(commands=['start','ban'])
def myc(m):
  reply_func(m)
  my_comd(m)

@bot.message_handler(func=lambda m : True)
def rm(m):
  my_comd(m)
  reply_func(m)
bot.infinity_polling()