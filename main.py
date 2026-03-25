import asyncio
import aiohttp
import random
import json
import base64
import time
import os
import multiprocessing
import math
import gc
import datetime
from pystyle import Colorate, Colors

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_info_banner():
    info_frame = """
   ____                _    _             
 |  _ \              | |  | |            
 | |_) | __ _  ___   | |__| |_   _ _   _ 
 |  _ < / _` |/ _ \  |  __  | | | | | | |
 | |_) | (_| | (_) | | |  | | |_| | |_| |
 |____/ \__,_|\___/  |_|  |_|\__,_|\__, |
                                    __/ |
                                   |___/ 
             
   MADE: Nguyen Bao Huy
 TOOL SPAM DISCORD PERMIUM
    """
    print(Colorate.Horizontal(Colors.white_to_blue, info_frame))

def print_color(text):
    print(Colorate.Horizontal(Colors.white_to_blue, text))

def print_live(text):
    print(Colorate.Horizontal(Colors.white_to_blue, text))

def print_die(text):
    print(Colorate.Horizontal(Colors.white_to_blue, text))

def now():
    return datetime.datetime.now().strftime("%H:%M:%S")

clear_screen()
display_info_banner()

# Nhập key tool
key_input = input(Colorate.Horizontal(Colors.white_to_blue, "[+] Nhap key tool: "))
if key_input.strip() != "baohuy":
    print_color("[+] Key sai! Vui long nhap lai")
    exit()

# Nhập nội dung spam
ngon_file = input(Colorate.Horizontal(Colors.white_to_blue, "[+] Nhap file ngon cua ban: "))
try:
    with open(ngon_file, "r", encoding="utf-8") as f:
        NDUNG = f.read().strip()
except FileNotFoundError:
    print_color("[+] Khong tim thay file ngon.")
    exit()

# ========== NHẬP CHANNEL ID TRỰC TIẾP ==========
print_color("\n[+] Nhap channel ID (moi dong 1 ID, nhap 'done' de ket thuc):")
KENH_TREO = []
while True:
    channel_input = input(Colorate.Horizontal(Colors.white_to_blue, "Channel ID: ")).strip()
    if channel_input.lower() == "done":
        break
    if channel_input.isdigit():
        KENH_TREO.append(int(channel_input))
        print_color(f"   [+] Da them channel: {channel_input}")
    elif channel_input:
        print_color(f"   [!] ID khong hop le: {channel_input}")

if not KENH_TREO:
    print_color("[+] Khong co ID chat hop le. Dung tool.")
    exit()

print_color(f"[+] Da them {len(KENH_TREO)} channel hop le.")

# ========== NHẬP TOKEN TRỰC TIẾP ==========
print_color("\n[+] Nhap token (moi dong 1 token, nhap 'done' de ket thuc):")
tokens = []
while True:
    token_input = input(Colorate.Horizontal(Colors.white_to_blue, "Token: ")).strip()
    if token_input.lower() == "done":
        break
    if token_input:
        tokens.append(token_input)
        print_color(f"   [+] Da them token: {token_input[:20]}...")

if not tokens:
    print_color("[+] Khong co token nao. Dung tool.")
    exit()

print_color(f"[+] Da them {len(tokens)} token.")

# ========== KIỂM TRA TOKEN ==========
async def check_token(session, token):
    url = "https://discord.com/api/v10/users/@me"
    headers = {"Authorization": token}
    try:
        async with session.get(url, headers=headers) as resp:
            return resp.status == 200
    except Exception:
        return False

async def check_all_tokens(tokens):
    live_tokens, dead_tokens = [], []
    connector = aiohttp.TCPConnector(ssl=False, limit_per_host=10)
    timeout = aiohttp.ClientTimeout(total=10)
    async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
        tasks = [check_token(session, t) for t in tokens]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for token, ok in zip(tokens, results):
            if ok is True:
                live_tokens.append(token)
                print_live(f"[{now()}] [LIVE] {token[:25]}...")
            else:
                dead_tokens.append(token)
                print_die(f"[{now()}] [DIE] {token[:25]}...")
    return live_tokens, dead_tokens

print_color("\n[+] Dang kiem tra token.")
live_tokens, dead_tokens = asyncio.run(check_all_tokens(tokens))

# Lưu token
with open("live.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(live_tokens))
with open("die.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(dead_tokens))

tokens = live_tokens
print_color(f"[+] Da loai bo {len(dead_tokens)} token die. Chi con {len(tokens)} token LIVE.")
if not tokens:
    print_color("[+] Khong co token hop le!!!")
    exit()

# ========== NHẬP DELAY ==========
token_delays = {}
print_color("\n[+] Nhap delay cho tung token:")
for i, token in enumerate(tokens, start=1):
    while True:
        try:
            delay = float(input(Colorate.Horizontal(Colors.white_to_blue, f"[+] Delay token {i} (giay): ")))
            token_delays[token] = delay
            break
        except ValueError:
            print_color("[+] Delay phai la so!")

clear_screen()
display_info_banner()
print_color(f"[+] Tong so token LIVE: {len(tokens)} | DIE: {len(dead_tokens)}")
print_color(f"[+] Tong so kenh hop le: {len(KENH_TREO)}")

# ========== PHẦN SPAM ==========
APIS = ["https://discord.com/api/v10", "https://discord.com/api/v9"]
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
]
ACCEPT_LANGS = ["en-US,en;q=0.9", "vi-VN,vi;q=0.9"]

def fke_brow(ua):
    if "Chrome" in ua and "Edg" not in ua:
        version = ua.split("Chrome/")[1].split(" ")[0]
        return "Chrome", version
    elif "Firefox" in ua:
        version = ua.split("Firefox/")[1].strip()
        return "Firefox", version
    return "Chrome", "120.0.0.0"

def random_headers(token):
    ua = random.choice(USER_AGENTS)
    lang = random.choice(ACCEPT_LANGS)
    browser_name, browser_version = fke_brow(ua)
    os_name, os_version = ("Windows", "10") if "Windows" in ua else ("Linux", "")
    props = {
        "os": os_name, "browser": browser_name, "device": "",
        "system_locale": "en-US", "browser_user_agent": ua,
        "browser_version": browser_version, "os_version": os_version,
        "release_channel": "stable", "client_build_number": random.randint(275000, 285000),
        "client_event_source": None
    }
    super_props = base64.b64encode(json.dumps(props, separators=(',', ':')).encode()).decode()
    return {
        "Accept": "*/*", "Accept-Language": lang, "Authorization": token,
        "Content-Type": "application/json", "Origin": "https://discord.com",
        "User-Agent": ua, "X-Super-Properties": super_props,
        "X-Discord-Timezone": "Asia/Ho_Chi_Minh"
    }

total_success = 0
total_success_lock = asyncio.Lock()

async def spam_nbh(session, token, channels, delay_time):
    global total_success
    payload = {"content": NDUNG, "tts": False}
    consecutive_errors = 0
    success_count = 0

    while True:
        for channel_id in channels:
            try:
                headers = random_headers(token)
                url = f"{random.choice(APIS)}/channels/{channel_id}/messages"
                timeout = aiohttp.ClientTimeout(total=15)
                async with session.post(url, headers=headers, json=payload, timeout=timeout) as resp:
                    status = resp.status
                    if status in [200, 201]:
                        success_count += 1
                        async with total_success_lock:
                            total_success += 1
                        token_short = token[:6]
                        print_live(f"[{now()}] {success_count} > [SUCCESS] > {token_short} > [NBH]")
                        consecutive_errors = 0
                    elif status == 401:
                        print_die(f"[{now()}] Token die: {token[:25]}...")
                        return
                    elif status == 429:
                        try:
                            data = await resp.json()
                            retry = data.get("retry_after", 1)
                        except Exception:
                            retry = 1
                        await asyncio.sleep(float(retry) + random.uniform(0.2, 1.0))
                        continue
                    else:
                        await asyncio.sleep(0.2)

                await asyncio.sleep(delay_time)

            except asyncio.CancelledError:
                return
            except Exception as e:
                consecutive_errors += 1
                backoff = min(5, 0.5 * (2 ** max(0, consecutive_errors - 1))) + random.uniform(0, 0.5)
                print_die(f"[{now()}] Loi khi gui: {e}, dang cho {backoff}s")
                await asyncio.sleep(backoff)

        if random.random() < 0.01:
            gc.collect()

async def worker_async(tokens_batch, channels):
    connector = aiohttp.TCPConnector(ssl=False, limit_per_host=10, limit=0)
    timeout = aiohttp.ClientTimeout(total=20)
    async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
        tasks = []
        for token in tokens_batch:
            delay_time = token_delays.get(token, 1.0)
            tasks.append(asyncio.create_task(spam_nbh(session, token, channels, delay_time)))
        await asyncio.gather(*tasks, return_exceptions=True)

def process_worker(tokens_batch):
    try:
        asyncio.run(worker_async(tokens_batch, KENH_TREO))
    except Exception as e:
        print_color(f"[{now()}] Process error: {e}")

def chunk_list(lst, n):
    for i in range(0, len(lst), n):
        yield lst[i:i + n]

if __name__ == "__main__":
    CPU_COUNT = multiprocessing.cpu_count()
    MAX_PROCESSES = min(4, CPU_COUNT) if CPU_COUNT > 0 else 1
    processes_count = min(MAX_PROCESSES, len(tokens))
    tokens_per_proc = math.ceil(len(tokens) / processes_count)

    processes = []
    for batch in chunk_list(tokens, tokens_per_proc):
        p = multiprocessing.Process(target=process_worker, args=(batch,))
        p.start()
        processes.append(p)
        time.sleep(0.5)

    try:
        for p in processes:
            p.join()
    except KeyboardInterrupt:
        print_color(f"[{now()}] Dang dung cac process")
        for p in processes:
            try:
                p.terminate()
            except Exception:
                pass
        print_color(f"[{now()}] Da dung.")
