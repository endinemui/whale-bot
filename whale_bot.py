import os
import re
from pyrogram import Client


def format_whale_post(log_text):
    # 1. Вытаскиваем цифры (BTC и USD) из твоего лога через регулярки
    btc_amount = re.search(r'([\d,.]+)\s?BTC', log_text)
    usd_amount = re.search(r'\(\$([\d,.]+)\s?[MK]\)', log_text)

    btc = btc_amount.group(1) if btc_amount else "0"
    usd = usd_amount.group(1) if usd_amount else "0"

    # 2. Собираем шаблон (наш золотой стандарт 280 симв.)
    # Каждое эмодзи весит по 2 символа в лимите Twitter
    post = (
        f"🚨🚨 ULTRA WHALE ALERT! 🚨🚨\n\n"
        f"{btc} $BTC (${usd}M+) moved to Unknown Wallet! 🐋💸\n\n"
        f"Massive liquidity shift detected! Institutional accumulation? "
        f"The data doesn't lie. 🚀📈 #Bitcoin #WhaleAlert #BTC"
    )

    # 3. Проверка лимита (Twitter V3)
    # Если больше 280 - обрезаем или сигналим
    if len(post) > 280:
        return post[:277] + "..."
    return post


def get_last_bot_message(chat_username, limit=1):
    api_id = os.getenv("TG_API_ID")
    api_hash = os.getenv("TG_API_HASH")
    bot_token = os.getenv("TG_BOT_TOKEN")

    if not api_id or not api_hash or not bot_token:
        raise RuntimeError(
            "Не установлены переменные окружения TG_API_ID, TG_API_HASH, TG_BOT_TOKEN"
        )

    with Client(
        "andrey_whale_bot",
        api_id=int(api_id),
        api_hash=api_hash,
        bot_token=bot_token,
    ) as app:
        history = app.get_history(chat_username, limit=limit)

    if not history:
        return None

    message = history[0]
    if message.text:
        return message.text
    if message.caption:
        return message.caption
    return None


if __name__ == "__main__":
    try:
        raw_log = get_last_bot_message("@Andrey_Whale_bot")
    except Exception as err:
        print("Ошибка при получении сообщений из Telegram:", err)
        raw_log = None

    if not raw_log:
        # Фоллбек, когда нет доступа или не удалось получить сообщение
        raw_log = "4,066.93 BTC ($264M+) moved to Unknown Wallet at 21:45"
        print("Используется тестовый лог:", raw_log)

    print("Сообщение из Telegram:", raw_log)
    post = format_whale_post(raw_log)
    print("\nГотовый пост для Twitter:\n", post)
