import urllib.request
import base64
import socket
import re
from concurrent.futures import ThreadPoolExecutor

SOURCES = [
    "https://githubusercontent.com",
    "https://githubusercontent.com",
    "https://githubusercontent.com",
    "https://githubusercontent.com",
    "https://githubusercontent.com",
    "https://githubusercontent.com"
]

def fetch_configs():
    raw_links = set()
    for url in SOURCES:
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=12) as resp:
                text = resp.read().decode('utf-8', errors='ignore')
                if "://" not in text:
                    try:
                        text = base64.b64decode(text).decode('utf-8', errors='ignore')
                    except Exception:
                        pass
                for line in text.splitlines():
                    line = line.strip()
                    if line.startswith(("vless://", "trojan://", "ss://")):
                        raw_links.add(line)
        except Exception:
            continue
    return list(raw_links)

def check_server(link):
    match = re.search(r'@([^:/?#]+):(\d+)', link)
    if not match:
        return None
    host, port = match.group(1), int(match.group(2))
    try:
        with socket.create_connection((host, port), timeout=3.0):
            return link
    except Exception:
        return None

def main():
    configs = fetch_configs()
    working = []
    with ThreadPoolExecutor(max_workers=40) as executor:
        for res in executor.map(check_server, configs[:400]):
            if res:
                working.append(res)
            if len(working) >= 30:
                break

    if not working and configs:
        working = configs[:20]

    payload = "\n".join(working)
    encoded = base64.b64encode(payload.encode('utf-8')).decode('utf-8')
    with open("sub.txt", "w", encoding="utf-8") as f:
        f.write(encoded)

if __name__ == "__main__":
    main()
