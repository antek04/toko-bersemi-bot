"""
TOKO BERSEMI — Telegram Bot Jasa Digital
Produk BUKAN baju. Jasa yang dijual:
- Chatbot WhatsApp / Telegram
- Desain Logo
- Website Toko / Company Profile
- Aplikasi Toko Online
- Aplikasi Kasir (POS)

Harga = Harga Pasar -15% (Nov 2026)
- Chatbot Basic: Pasar Rp1.500.000 -> Jual Rp1.275.000
- Chatbot AI Premium: Pasar Rp3.000.000 -> Jual Rp2.550.000
- Logo: Pasar Rp1.000.000 -> Jual Rp850.000
- Website Toko: Pasar Rp2.500.000 -> Jual Rp2.125.000
- Aplikasi Toko: Pasar Rp5.000.000 -> Jual Rp4.250.000
- Aplikasi Kasir Starter: Pasar Rp3.990.000 -> Jual Rp3.390.000
- Aplikasi Kasir Bisnis: Pasar Rp8.000.000 -> Jual Rp6.800.000
- Paket Lengkap UMKM: Pasar Rp5.000.000 -> Jual Rp4.250.000
"""
import os, logging, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes, ConversationHandler
load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN", "ISI_TOKEN_DARI_BOTFATHER")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID", "")
BOT_USERNAME = os.getenv("BOT_USERNAME", "tokobersemi_bot")
logging.basicConfig(level=logging.INFO)
JASA = {
    "chatbot_basic": {"nama": "Chatbot WA/Telegram Basic", "harga_pasar": 1500000, "harga": 1275000, "desc": "Balas otomatis harga/stok/order, 2 hari jadi."},
    "chatbot_ai": {"nama": "Chatbot AI Premium", "harga_pasar": 3000000, "harga": 2550000, "desc": "Chatbot AI + order + rekap Sheet, API resmi, 7 hari."},
    "logo": {"nama": "Desain Logo", "harga_pasar": 1000000, "harga": 850000, "desc": "Logo minimalis, 1 logo + 2 revisi, PNG/JPG."},
    "website": {"nama": "Website Toko", "harga_pasar": 2500000, "harga": 2125000, "desc": "1-5 halaman, katalog + tombol WA, domain+hosting 1 thn."},
    "app_toko": {"nama": "Aplikasi Toko Online", "harga_pasar": 5000000, "harga": 4250000, "desc": "Web + Android, keranjang, checkout, dashboard."},
    "kasir_starter": {"nama": "Aplikasi Kasir Starter", "harga_pasar": 3990000, "harga": 3390000, "desc": "Kasir 1 toko, barcode, QRIS, struk, stok otomatis."},
    "kasir_bisnis": {"nama": "Aplikasi Kasir Bisnis", "harga_pasar": 8000000, "harga": 6800000, "desc": "Starter + stok, hak akses, laporan laba, dashboard."},
    "paket_umkm": {"nama": "Paket Lengkap UMKM", "harga_pasar": 5000000, "harga": 4250000, "desc": "Chatbot Basic + Website + Logo. Paling hemat!"},
    "reels_simple": {"nama": "Edit Video Reels Simple", "harga_pasar": 150000, "harga": 127500, "desc": "Edit Reels 30-60 detik, potong + caption + musik."},
    "reels_premium": {"nama": "Edit Video Reels Premium", "harga_pasar": 500000, "harga": 425000, "desc": "Edit Reels + efek, transisi, teks animasi."},
}
NAMA, DETAIL, KONFIRMASI = range(3)
def rp(n): return f"Rp{n:,}".replace(",", ".")
def menu_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🛠️ Lihat Jasa", callback_data="katalog")],
        [InlineKeyboardButton("💰 Harga Promo -15%", callback_data="harga")],
        [InlineKeyboardButton("🛒 Pesanan Saya", callback_data="keranjang")],
        [InlineKeyboardButton("💬 Chat Admin", url=f"https://t.me/{BOT_USERNAME}")],
        [InlineKeyboardButton("🌐 Buka Web Toko Bersemi", url="https://toko-bersemi.example.com")],
    ])
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = ("Halo kak! Selamat datang di *TOKO BERSEMI* 🛠️\nJasa Digital untuk UMKM — bukan jual baju.\n\n*Semua harga DISKON 15% dari harga pasar:*\n• Chatbot Basic: ~~Rp1.500.000~~ → *Rp1.275.000*\n• Chatbot AI Premium: ~~Rp3.000.000~~ → *Rp2.550.000*\n• Desain Logo: ~~Rp1.000.000~~ → *Rp850.000*\n• Website Toko: ~~Rp2.500.000~~ → *Rp2.125.000*\n• Aplikasi Toko: ~~Rp5.000.000~~ → *Rp4.250.000*\n• Aplikasi Kasir Starter: ~~Rp3.990.000~~ → *Rp3.390.000*\n• Aplikasi Kasir Bisnis: ~~Rp8.000.000~~ → *Rp6.800.000*\n• Paket Lengkap UMKM: ~~Rp5.000.000~~ → *Rp4.250.000*\n• Edit Reels Simple: ~~Rp150.000~~ → *Rp127.500*\n• Edit Reels Premium: ~~Rp500.000~~ → *Rp425.000*\n\nPilih menu di bawah 👇")
    await update.message.reply_text(text, parse_mode="Markdown", reply_markup=menu_keyboard())
async def katalog(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query; await q.answer()
    lines = ["*JASA TOKO BERSEMI* — Promo -15%:\n"]
    for key, p in JASA.items():
        lines.append(f"• *{p['nama']}*\n  ~~{rp(p['harga_pasar'])}~~ → *{rp(p['harga'])}*\n  {p['desc']}\n")
    kb = [[InlineKeyboardButton(f"➕ {p['nama']} — {rp(p['harga'])}", callback_data=f"add_{key}")] for key, p in JASA.items()]
    kb.append([InlineKeyboardButton("✅ Pesan Sekarang", callback_data="checkout")])
    kb.append([InlineKeyboardButton("⬅️ Kembali", callback_data="menu")])
    await q.edit_message_text("\n".join(lines), parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(kb))
async def harga(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query; await q.answer()
    text = "*HARGA PROMO -15%*\n\nChatbot Basic Rp1.275.000\nChatbot AI Rp2.550.000\nLogo Rp850.000\nWebsite Rp2.125.000\nApp Toko Rp4.250.000\nKasir Starter Rp3.390.000\nKasir Bisnis Rp6.800.000\nPaket UMKM Rp4.250.000\nEdit Reels Simple Rp127.500\nEdit Reels Premium Rp425.000\n\nDP 50% untuk mulai, pelunasan setelah jadi."
    await q.edit_message_text(text, parse_mode="Markdown", reply_markup=menu_keyboard())
async def tambah(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query; await q.answer()
    key = q.data.replace("add_", ""); cart = context.user_data.get("cart", {}); cart[key] = cart.get(key, 0) + 1; context.user_data["cart"] = cart; p = JASA[key]
    await q.edit_message_text(f"✅ *{p['nama']}* ditambahkan.\nHarga: {rp(p['harga'])}\n\nLanjut atau pesan sekarang?", parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🛠️ Lihat Jasa Lain", callback_data="katalog")],[InlineKeyboardButton("✅ Pesan Sekarang", callback_data="checkout")]]))
async def lihat_keranjang(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query; await q.answer(); cart = context.user_data.get("cart", {})
    if not cart:
        await q.edit_message_text("Belum ada jasa dipilih. Yuk lihat katalog dulu!", reply_markup=menu_keyboard()); return
    total = 0; lines = ["*PESANAN SAYA:*\n"]
    for key, qty in cart.items():
        p = JASA[key]; sub = p["harga"] * qty; total += sub; lines.append(f"• {p['nama']} x{qty} = {rp(sub)}")
    lines.append(f"\n*Total: {rp(total)}*\nDP 50%: {rp(total//2)}")
    await q.edit_message_text("\n".join(lines), parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Pesan Sekarang", callback_data="checkout")],[InlineKeyboardButton("⬅️ Kembali", callback_data="menu")]]))
async def checkout(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query; await q.answer(); cart = context.user_data.get("cart", {})
    if not cart:
        await q.edit_message_text("Pilih jasa dulu ya kak.", reply_markup=menu_keyboard()); return ConversationHandler.END
    await q.edit_message_text("Untuk pesan, kirim *nama lengkap + nama usaha* kamu dulu ya kak:", parse_mode="Markdown"); return NAMA
async def terima_nama(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["nama"] = update.message.text; await update.message.reply_text("Siap! Sekarang kirim *detail kebutuhan* kamu (contoh: toko sembako, butuh kasir + stok, warna logo hijau):", parse_mode="Markdown"); return DETAIL
async def terima_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["detail"] = update.message.text; cart = context.user_data.get("cart", {}); total = sum(JASA[k]["harga"] * v for k, v in cart.items())
    lines = ["*KONFIRMASI PESANAN — TOKO BERSEMI:*\n"]
    for k, v in cart.items(): lines.append(f"• {JASA[k]['nama']} x{v} = {rp(JASA[k]['harga']*v)}")
    lines.append(f"\n*Total: {rp(total)}*\nDP 50%: {rp(total//2)}"); lines.append(f"\nNama/Usaha: {context.user_data['nama']}\nDetail: {context.user_data['detail']}"); lines.append("\nKetik YA untuk konfirmasi, atau BATAL untuk batal.")
    await update.message.reply_text("\n".join(lines), parse_mode="Markdown"); return KONFIRMASI
async def konfirmasi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.text.strip().upper() != "YA":
        await update.message.reply_text("Pesanan dibatalkan.", reply_markup=menu_keyboard()); return ConversationHandler.END
    cart = context.user_data.get("cart", {}); total = sum(JASA[k]["harga"] * v for k, v in cart.items())
    order_text = f"🛠️ *ORDER BARU — TOKO BERSEMI*\n\nPembeli: {update.message.from_user.full_name} (@{update.message.from_user.username})\nNama/Usaha: {context.user_data.get('nama')}\nDetail: {context.user_data.get('detail')}\n\n"
    for k, v in cart.items(): order_text += f"• {JASA[k]['nama']} x{v}\n"
    order_text += f"\n*Total: {rp(total)} | DP 50%: {rp(total//2)}*"
    if ADMIN_CHAT_ID:
        try: await context.bot.send_message(chat_id=int(ADMIN_CHAT_ID), text=order_text, parse_mode="Markdown")
        except Exception as e: logging.error(f"Gagal kirim ke admin: {e}")
    context.user_data["cart"] = {}
    await update.message.reply_text(f"Terima kasih kak! Pesanan diterima. Total *{rp(total)}*, DP 50% *{rp(total//2)}*.\nKami hubungi untuk briefing & pembayaran DP ya.", parse_mode="Markdown", reply_markup=menu_keyboard()); return ConversationHandler.END
async def kembali_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query; await q.answer(); await q.edit_message_text("Pilih menu:", reply_markup=menu_keyboard())

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Toko Bersemi bot OK")
    def log_message(self, *args):
        pass

def start_health_server():
    port = int(os.getenv("PORT", "10000"))
    HTTPServer(("0.0.0.0", port), HealthHandler).serve_forever()

def main():
    threading.Thread(target=start_health_server, daemon=True).start()
    app = Application.builder().token(TOKEN).build()
    conv = ConversationHandler(entry_points=[CallbackQueryHandler(checkout, pattern="^checkout$")], states={NAMA: [MessageHandler(filters.TEXT & ~filters.COMMAND, terima_nama)], DETAIL: [MessageHandler(filters.TEXT & ~filters.COMMAND, terima_detail)], KONFIRMASI: [MessageHandler(filters.TEXT & ~filters.COMMAND, konfirmasi)]}, fallbacks=[])
    app.add_handler(CommandHandler("start", start)); app.add_handler(CallbackQueryHandler(katalog, pattern="^katalog$")); app.add_handler(CallbackQueryHandler(harga, pattern="^harga$")); app.add_handler(CallbackQueryHandler(tambah, pattern="^add_")); app.add_handler(CallbackQueryHandler(lihat_keranjang, pattern="^keranjang$")); app.add_handler(CallbackQueryHandler(kembali_menu, pattern="^menu$")); app.add_handler(conv)
    print("Bot Toko Bersemi jalan... /start untuk test"); app.run_polling()
if __name__ == "__main__":
    main()
