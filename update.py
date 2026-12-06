import urllib.request
import base64
import ssl
import socket
import re
from concurrent.futures import ThreadPoolExecutor

SOURCES = [
    "https://raw.githubusercontent.com/kort0881/vpn-vless-configs-russia/main/githubmirror/clean/vless.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-config/main/Splitted-By-Protocol/vless.txt",
    "https://githubusercontent.com",
    "https://githubusercontent.com",
    "https://githubusercontent.com",
    "https://githubusercontent.com"
]

def check_alive(link):
    match = re.search(r'@([^:/?#]+):(\d+)', link)
    if not match:
        return None
    host, port = match.group(1), int(match.group(2))
    try:
        with socket.create_connection((host, port), timeout=2.5):
            return link
    except Exception:
        return None

def main():
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    raw_links = []
    seen = set()

    for url in SOURCES:
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
            )
            with urllib.request.urlopen(req, timeout=15, context=ctx) as resp:
                raw = resp.read().decode("utf-8", errors="ignore").strip()
                if "://" not in raw and len(raw) > 20:
                    try:
                        raw = base64.b64decode(raw + "===").decode("utf-8", errors="ignore")
                    except Exception:
                        pass

                for line in raw.splitlines():
                    line = line.strip()
                    if not line.startswith(("vless://", "trojan://")):
                        continue
                    if "mlkem" in line:
                        continue
                    base_part = line.split("#")[0].strip()
                    if " " in base_part or len(base_part) < 25:
                        continue
                    if base_part not in seen:
                        seen.add(base_part)
                        raw_links.append(base_part)
        except Exception as e:
            print(f"Skip {url}: {e}")

    print(f"Fetched total: {len(raw_links)}")
    alive = []
    with ThreadPoolExecutor(max_workers=40) as ex:
        for res in ex.map(check_alive, raw_links[:500]):
            if res:
                alive.append(f"{res}#MyVPN_{len(alive)+1}")
            if len(alive) >= 40:
                break

    print(f"Alive saved: {len(alive)}")
    if alive:
        payload = "\n".join(alive)
        encoded = base64.b64encode(payload.encode("utf-8")).decode("utf-8")
        with open("sub.txt", "w", encoding="utf-8") as f:
            f.write(encoded)

if __name__ == "__main__":
    main()
