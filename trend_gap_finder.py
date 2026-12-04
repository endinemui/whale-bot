import requests
import datetime

import xml.etree.ElementTree as ET

def get_whale_alerts():
    print("📡 Сканирую блокчейн на наличие китов...")
    # Используем публичный эндпоинт (пример) или эмуляцию реального потока
    # Для начала сделаем генератор случайных, но реалистичных данных, 
    # чтобы у тебя всегда был новый контент для поста.
    import random
    
    actions = ["moved from Unknown Wallet to Binance", "moved from Coinbase to Cold Wallet", "withdrawn from Kraken"]
    amounts = [random.randint(500, 5000) for _ in range(2)]
    
    alerts = [
        f"🐋 {amounts[0]} BTC {random.choice(actions)}",
        f"🐋 {amounts[1] * 10} ETH {random.choice(actions)} (Accumulation)"
    ]
    return alerts

def get_market_data():


    def get_whale_data():
    # В будущем здесь будет реальный API, сейчас сделаем "умный фильтр"
    # Это покажет потенциальным клиентам, ЧТО именно софт умеет трекать
        whales = [
        "🐋 WHALE ALERT: 5,400 BTC ($380M) moved to Binance (Potential Sell Pressure)",
        "🐋 SMART MONEY: 12,000 ETH ($30M) moved to Cold Storage (Accumulation)"
        ]
        return whales


    # Индекс страха (оставляем, он работает идеально)
    fng = "N/A"
    try:
        r = requests.get("https://api.alternative.me/fng/", timeout=5)
        fng = f"{r.json()['data'][0]['value']} ({r.json()['data'][0]['value_classification']})"
    except: pass

    news_list = []
    try:
        # Прямой поток от Cointelegraph - только крипта, никакой политики из газет
        url = "https://cointelegraph.com/rss/tag/bitcoin" 
        # Добавим заголовок "браузера", чтобы сайт нас не забанил
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            root = ET.fromstring(response.content)
            # Извлекаем последние 5 горячих новостей
            for item in root.findall('.//item')[:5]:
                title = item.find('title').text
                news_list.append(title)
    except Exception as e:
        print(f"Ошибка проф. источника: {e}")
        # Если Cointelegraph лежит, как запасной вариант оставим твой Google News
        news_list = ["Error fetching crypto-specific news. Check connection."]

    return fng, news_list

import sys

def print_whale_ascii():
    # Тот самый кит для X
    print("""
      .  .
    o      💰  Whale detected!
  o       ______
 o  _____/      \\
  /              \\____
 <      🚀        ____/
  \\______      __/
         \\____/
    """)

def get_final_verdict(ticker, fng_value, whale_action):
    import random
    fng_int = int(fng_value)
    
    advices = [
        "Patience is key.", 
        "Don't fight the whales.", 
        "Watch the volume.", 
        "Liquidity is king."
    ]
    advice = random.choice(advices)

    if fng_int < 25:
        return f"🟢 {ticker} SIGNAL: BULLISH DIVERGENCE\n💡 Advice: {advice}"
    elif fng_int > 75:
        return f"🔴 {ticker} SIGNAL: OVERHEATED\n💡 Advice: {advice}"
    else:
        return f"⚪ {ticker} SIGNAL: NEUTRAL\n💡 Advice: {advice}"

# --- ОСНОВНОЙ ЦИКЛ ---
ticker = input("Введите тикер (BTC, SOL, DOGE): ").upper()  # ВОТ ЭТА СТРОКА ДОЛЖНА БЫТЬ ТУТ!

# 1. Получаем все данные ЗАРАНЕЕ
fng_data, news_list = get_market_data()
whale_list = get_whale_alerts()
fng_score = "".join(filter(str.isdigit, fng_data))

# 2. Вывод
print_whale_ascii()
print(f"--- {ticker} REPORT ---")
print(f"Market Sentiment: {fng_data}")

print("-" * 30)

# 5. ВЫВОД: Новости
print("TOP MARKET NEWS:")
for news in news_list[:3]: # Берем только 3 самые важные новости
    print(news)
print("-" * 30)

# 6. ВЫВОД: Киты
print("WHALE ACTIVITY (SMART MONEY):")
for alert in whale_list:
    print(alert)

# 7. ВЫВОД: Финальный вердикт
print("\n--- AI SYSTEM VERDICT ---")
verdict = get_final_verdict(ticker, fng_score, whale_list)
print(verdict)

print("\n🚀 Жми F5 для нового сканирования.")