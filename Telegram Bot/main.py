from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

Token = "7157349531:AAGgQ7YGUXpDrUOtQTbcK3Gkw-s6QQUEB5U"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Hey, Welcome To Dreamers Galaxy !! Myself Galadrial, The Elf Of Elvian Kingdom\nTo Get Started Type /Help")
    

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("""
===================================
To Get Commands Always Type /Help
===================================

YouTube Commands:

    /Channels -> Get All Channels OF DreamerX
    /Ed -> Subscribe To Education Channel
    /Gaming -> Subscribe To Gaming Channel 
    /vlog -> Subscribe To Vlog Channel 
    /Edn -> Subscribe To Education Channel (English Language)
    
Whatsapp Commands:

    /WJoin -> To Join Whatsapp Community Channel
    /Wcontact -> Directly Contact Me On Whatsapp

Social Media Commands:

    /Insta -> Follow Me On Instagram
    /Facebook -> Follow My FaceBook Page
    /Twitter -> Follow Me On Twitter
    /Linkedin -> Connect With Me On Linkedin
    /Threads -> Follow Me On Threads
    /Reddit -> Follow My Reddit Community
    /Discord -> Join My Discord Server

Shop My NABL Certified Ayurvedic Products:
    /Shop -> Go To My Website Directly
    /Products -> To Checkout My Products
    /Support -> Contact Me Directly

Join My Startup Project:
    /Info -> To Know About The Project
    /Form -> To Fill Out The Form
    
Directly Access My Paid Services:
    /S_Channel -> To Create Your Own YouTube Channel
    /S_Teacher -> To Get Tutoring Directly By Dreamer X
    /S_Thumbnail -> To Get Customized Thumbnails
    /S_IT -> To Get Professional Tech Support
    
** This Bot Is Officially Created By DreamerX and
Can't Be Added In Any Group **
""")

async def channels_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("""
Gaming Channel
    www.youtube.com/@DreamerX0?sub_confirmation=1

Education Channel (Hindi)
    www.youtube.com/@DreamerBhai?sub_confirmation=1
    
Vlog Channel
    www.youtube.com/@DreamerXVlog?sub_confirmation=1
    
Education Channel (English)
    www.youtube.com/@DreamerBrother?sub_confirmation=1
""")
    
async def ed_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("""
My Education Channel (Hindi)
    www.youtube.com/@DreamerBhai?sub_confirmation=1
""")
async def edn_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("""
My Education Channel (English)
    www.youtube.com/@DreamerBrother?sub_confirmation=1
""")
async def gaming_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("""
My Gaming Channel
    www.youtube.com/@DreamerX0?sub_confirmation=1
""")
async def vlog_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("""
My Vlog Channel
    www.youtube.com/@DreamerXVlog?sub_confirmation=1
""")


app = ApplicationBuilder().token(Token).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("channels", channels_command))
app.add_handler(CommandHandler("ed", ed_command))
app.add_handler(CommandHandler("edn", edn_command))
app.add_handler(CommandHandler("gaming", gaming_command))
app.add_handler(CommandHandler("vlog", vlog_command))

app.run_polling()
