import requests
import time
import pandas as pd
from datetime import datetime
from rich.console import Console
from rich.panel import Panel

console = Console()

import os
from dotenv import load_dotenv

load_dotenv(override=True)

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
THRESHOLD = 100
LOG_FILE = "whale_log.txt"
EXCHANGES_DB = "exchanges.csv"

# History to prevent duplicates
sent_txs = []

try:
    known_addresses = pd.read_csv(EXCHANGES_DB).set_index('address')['name'].to_dict()
    console.print(f"[bold green]Database loaded.[/]")
except:
    known_addresses = {}

def send_telegram(message):
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        clean_msg = message.replace("[bold white]", "").replace("[/]", "").replace("[bold green]", "").replace("[bold red]", "").replace("[bold yellow]", "").replace("[bold blink red]", "")
        requests.post(url, data={"chat_id": CHAT_ID, "text": clean_msg}, timeout=5)
    except Exception as e:
        console.print(f"[red]TG Error: {e}[/]")

def log_to_file(message):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | {message}\n")

def check_whales():
    global sent_txs
    console.print(f"[bold blue]Scanning Network...[/] [white]{datetime.now().strftime('%H:%M:%S')}[/]")
    try:
        response = requests.get("https://blockchain.info/unconfirmed-transactions?format=json", timeout=10)
        data = response.json()
        
        for tx in data['txs']:
            tx_hash = tx['hash']
            
            # --- DUPLICATE FILTER ---
            if tx_hash in sent_txs:
                continue
                
            total_value = sum(out['value'] for out in tx['out']) / 100000000
            
            if total_value >= THRESHOLD:
                is_mega_whale = total_value >= 1000
                alert_prefix = "🚨🚨🚨 MEGA WHALE ALERT! 🚨🚨🚨" if is_mega_whale else "🐋 WHALE DETECTED!"
                panel_style = "bold blink red" if is_mega_whale else "magenta"
                
                dest_label = "Unknown Wallet"
                market_pressure = "NEUTRAL"
                
                for out in tx['out']:
                    addr = out.get('addr', '')
                    for known_addr, name in known_addresses.items():
                        if known_addr in addr:
                            dest_label = f"🚨 {name}"
                            market_pressure = "⚠️ HIGH (Inflow)"
                            break

                tg_msg = (f"{alert_prefix}\n"
                          f"Amount: {'🌟 ' if is_mega_whale else ''}{total_value:.2f} BTC\n"
                          f"Destination: {dest_label}\n"
                          f"Market Pressure: {market_pressure}\n"
                          f"{'🛑 MASSIVE LIQUIDITY MOVEMENT!' if is_mega_whale else ''}")
                
                console.print(Panel(tg_msg, title="[bold yellow]RADAR[/]", border_style=panel_style))
                log_to_file(tg_msg.replace("\n", " | "))
                send_telegram(tg_msg)
                
                # Update history
                sent_txs.append(tx_hash)
                if len(sent_txs) > 100:
                    sent_txs.pop(0)
                
    except Exception as e:
        time.sleep(5)

console.print(Panel.fit("V3.3 PRO ONLINE\nNo Duplicates | TG Alerts Active", style="bold green"))

while True:
    check_whales()
    time.sleep(60)

