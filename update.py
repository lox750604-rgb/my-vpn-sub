import urllib.request
import base64
import ssl

SOURCES = [
    "https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/super-sub.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-config/main/Splitted-By-Protocol/vless.txt",
    "https://raw.githubusercontent.com/barry-far/V2ray-config/main/Splitted-By-Protocol/trojan.txt",
    "https://raw.githubusercontent.com/0xRadikal/Free-v2ray-Configs/main/top100.txt",
    "https://raw.githubusercontent.com/Alirewa/V2ray-Configs/main/config.txt",
    "https://githubusercontent.com"
]

def main():
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    links = []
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
                    if line.startswith(("vless://", "trojan://", "hysteria2://", "tuic://", "ss://")):
                        if line not in seen:
                            seen.add(line)
                            links.append(line)
                    if len(links) >= 60:
                        break
        except Exception as e:
            print(f"Skip {url}: {e}")
        if len(links) >= 60:
            break

    print(f"Collected {len(links)} servers")
    payload = "\n".join(links)
    encoded = base64.b64encode(payload.encode("utf-8")).decode("utf-8")

    with open("sub.txt", "w", encoding="utf-8") as f:
        f.write(encoded)

if __name__ == "__main__":
    main()
