import requests

def get_market_data():
    # Используем /events - это самый надежный способ найти живые торги
    url = "https://gamma-api.polymarket.com/events?active=true&closed=false&limit=15"
    
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            events = response.json()
            print(f"\n--- ⚡️ ЖИВОЙ ЭФИР: {len(events)} СОБЫТИЙ ---")
            
            for event in events:
                title = event.get('title', 'Без названия')
                # Внутри события берем первый попавшийся рынок
                markets = event.get('markets', [])
                
                if markets:
                    m = markets[0]
                    # Достаем актуальную цену
                    prices = m.get('outcomePrices', [])
                    if prices and len(prices) > 0:
                        try:
                            prob = float(str(prices[0]).strip('[]" ')) * 100
                            # Если цена реальная (не 0 и не 100), выводим
                            if 0.1 < prob < 99.9:
                                print(f"📍 {title[:55]}... -> {prob:.1f}%")
                        except:
                            continue
            print("------------------------------------------\n")
        else:
            print(f"Ошибка сервера: {response.status_code}")
            
    except Exception as e:
        print(f"Ошибка в коде: {e}")

get_market_data()