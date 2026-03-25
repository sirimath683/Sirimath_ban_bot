import logging
import asyncio
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler, MessageHandler, filters

# Logging setup
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# --- CONFIGURATION ---
TOKEN = '7990167712:AAEHaWi6JxlhUiO-h7b2Q0ekhbKAPVgySd8'
ADMIN_ID = 7871773175 

premium_users = {7871773175} 
all_users = {7871773175}
awaiting_number = set()
ban_history = []
user_usage = {}

# --- HELPER FUNCTIONS ---
def is_premium(user_id):
    return user_id in premium_users or user_id == ADMIN_ID

def can_use_today(user_id):
    if user_id == ADMIN_ID: return True
    today = datetime.now().date()
    if user_id in user_usage:
        if user_usage[user_id] == today:
            return False
    return True

async def send_progress_bar(message):
    bar_length = 10
    for i in range(11):
        percent = i * 10
        filled = i
        bar = '█' * filled + '░' * (bar_length - filled)
        await message.edit_text(f"📡 **INJECTING EXPLOIT...**\n`[{bar}]` {percent}%")
        await asyncio.sleep(0.4)

# --- COMMAND HANDLERS ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    all_users.add(user.id)
    text = (
        f"🔥 **SIRIMATH PRIVATE TERMINAL** 🔥\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🛰️ **OPERATOR:** `{user.first_name}`\n"
        f"📡 **SERVER:** `V3.5 STABLE` 🟢\n"
        f"🛡️ **STATUS:** {'💎 PREMIUM' if is_premium(user.id) else '👤 UNAUTHORIZED'}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"Welcome to the high-priority exploit terminal.\n\n"
        f"⚠️ *OWNERSHIP: SIRIMATH DEV </>*"
    )
    keyboard = [[InlineKeyboardButton("START BAN 🥶", callback_data='ban')],
                [InlineKeyboardButton("📡 SYSTEM LOGS", callback_data='status'),
                 InlineKeyboardButton("💎 MY RANK", callback_data='premium')],
                [InlineKeyboardButton("👑 OWNER", url='https://t.me/sirimath_hack')]]
    await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown')

# --- ADMIN ONLY COMMANDS ---
async def admin_cmds(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return # Admin නෙමෙයි නම් කිසිම රිප්ලයි එකක් දෙන්නේ නැහැ

    cmd_text = (
        f"🛠️ **ADMIN COMMAND CENTER** 🛠️\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"

        f"👤 **User Management:**\n"

        f"• `/addprem [ID]` - Add premium user\n"

        f"• `/delprem [ID]` - Remove premium user\n\n"

        f"📊 **Bot Management:**\n"

        f"• `/banlist` - View all attacked numbers\n"

        f"• `/broadcast [Text]` - Message to all users\n\n"

        f"🔍 **Utilities:**\n"

        f"• `/getid` - Get your Telegram ID\n"

        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"⚠️ *PRIVATE ACCESS ONLY*"
    )
    await update.message.reply_text(cmd_text, parse_mode='Markdown')

async def ban_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    if not ban_history:
        await update.message.reply_text("ℹ️ Log empty.")
        return
    await update.message.reply_text("💀 **BAN LOGS:**\n" + "\n".join([f"- `{n}`" for n in ban_history]), parse_mode='Markdown')

async def broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    msg = " ".join(context.args)
    if not msg: return
    count = 0
    for user in all_users:
        try:
            await context.bot.send_message(chat_id=user, text=f"📢 **ADMIN ANNOUNCEMENT:**\n\n{msg}", parse_mode='Markdown')
            count += 1
        except: continue
    await update.message.reply_text(f"✅ Sent to {count} users.")

# --- USER COMMANDS ---
async def get_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Your ID: `{update.effective_user.id}`", parse_mode='Markdown')

# --- AUTH MANAGEMENT ---
async def add_prem(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    try:
        tid = int(context.args[0])
        premium_users.add(tid)
        await update.message.reply_text(f"✅ User `{tid}` is now Premium.")
    except: await update.message.reply_text("Usage: `/addprem ID`")

async def del_prem(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    try:
        tid = int(context.args[0])
        premium_users.discard(tid)
        await update.message.reply_text(f"🗑️ User `{tid}` access revoked.")
    except: await update.message.reply_text("Usage: `/delprem ID`")

# --- CALLBACKS ---
async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    uid = query.from_user.id
    await query.answer()

    if query.data == 'ban':
        if not is_premium(uid):
            await query.edit_message_text("❌ **NO LICENSE FOUND**\nContact @Sirimath_hack to buy.")
        elif not can_use_today(uid):
            await query.edit_message_text("🚫 **DAILY LIMIT REACHED**\nYou can only launch 1 exploit per 24h.")
        else:
            awaiting_number.add(uid)
            await query.edit_message_text("🧨 **TARGET ACQUISITION**\n\nEnter WhatsApp number (+ country code):")
    
    elif query.data == 'status':
        await query.edit_message_text(f"📡 **SYSTEM STATS**\nUsers: `{len(all_users)}` | Attacks: `{len(ban_history)}`", parse_mode='Markdown')
    elif query.data == 'premium':
        status = "👑 ADMIN" if uid == ADMIN_ID else ("💎 PREMIUM" if uid in premium_users else "👤 FREE USER")
        await query.edit_message_text(f"⭐ **RANK:** `{status}`", parse_mode='Markdown')

# --- BAN LOGIC ---
async def ban_process(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if not is_premium(uid): return

    if uid in awaiting_number:
        number = update.message.text
        awaiting_number.discard(uid)
        
        if uid != ADMIN_ID:
            await context.bot.send_message(chat_id=ADMIN_ID, text=f"🔔 **LOG:** `{uid}` targetted `{number}`")

        msg = await update.message.reply_text(f"⏳ **CONNECTING TO V16 Server...**")
        await asyncio.sleep(1)
        
        await send_progress_bar(msg)
        
        await msg.edit_text("🛰️ **BYPASSING WHATSAPP ENCRYPTION...**")
        await asyncio.sleep(1.5)
        
        await msg.edit_text(
            f"✅ **BAN SUCCESSFUL!**\n\n🎯 **Target:** `{number}`\n💀 **Status:** Permanently Terminated\n\n🔥 *BANNED BY SIRIMATH 💀*", 
            parse_mode='Markdown'
        )
        
        ban_history.append(number)
        user_usage[uid] = datetime.now().date()

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("cmd", admin_cmds)) # ඔයා ඉල්ලපු අලුත් කමාන්ඩ් එක
    app.add_handler(CommandHandler("getid", get_id))
    app.add_handler(CommandHandler("banlist", ban_list))
    app.add_handler(CommandHandler("addprem", add_prem))
    app.add_handler(CommandHandler("delprem", del_prem))
    app.add_handler(CommandHandler("broadcast", broadcast))
    
    app.add_handler(CallbackQueryHandler(handle_buttons))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), ban_process))
    
    print("SIRIMATH PRIVATE PRO IS LIVE! 🚀")
    app.run_polling()
