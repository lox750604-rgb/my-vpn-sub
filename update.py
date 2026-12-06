import urllib.request
import base64
import ssl

SOURCES = [
    "https://githubusercontent.com",
    "https://githubusercontent.com",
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
                headers={"User-Agent": "Mozilla/5.0"}
            )
            with urllib.request.urlopen(req, timeout=15, context=ctx) as resp:
                raw = resp.read().decode("utf-8", errors="ignore").strip()
                if "://" not in raw and len(raw) > 20:
                    try:
                        raw = base64.b64decode(raw + "===").decode("utf-8", errors="ignore")
                    except Exception:
                        pass

                for i, line in enumerate(raw.splitlines()):
                    line = line.strip()
                    if not line.startswith(("vless://", "trojan://")):
                        continue
                    if "mlkem" in line or " " in line.split("#")[0]:
                        continue
                    base_part = line.split("#")[0]
                    if base_part not in seen:
                        seen.add(base_part)
                        clean_link = f"{base_part}#MyVPN_{len(links)+1}"
                        links.append(clean_link)
                    if len(links) >= 40:
                        break
        except Exception as e:
            print(f"Skip {url}: {e}")
        if len(links) >= 40:
            break

    payload = "\n".join(links)
    encoded = base64.b64encode(payload.encode("utf-8")).decode("utf-8")

    with open("sub.txt", "w", encoding="utf-8") as f:
        f.write(encoded)

if __name__ == "__main__":
    main()
