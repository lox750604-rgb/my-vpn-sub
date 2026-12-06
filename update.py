import urllib.request
import base64
import ssl

SOURCES = [
    "https://githubusercontent.com",
    "https://githubusercontent.com",
    "https://githubusercontent.com",
    "https://githubusercontent.com"
]

BACKUP_LINKS = [
    "vless://ef05d108-108d-42af-a6e4-95fa1f24fbf1@85.155.226.40:20753?security=reality&encryption=none&pbk=PF8LdirtBEOQ_w9-1-i3mhgeFYbIQ1iOu1FPCfxUHQo&headerType=none&fp=chrome&type=tcp&sni=yahoo.com&sid=2efbb0033df59520#MyVPN_1",
    "vless://04812b68-47ad-48ee-b96d-ab9127679634@147.45.61.144:443?security=reality&encryption=none&pbk=tmiOsPsVgiWU7usQWetCpVdEp3ZTWl9tPY-r399JdCs&headerType=none&type=tcp&flow=xtls-rprx-vision&sni=s2.frenchymyrsep.click&sid=b725584749527b07#MyVPN_2",
    "vless://9412d680-6db4-436c-ba67-13eae8fb609b@87.58.203.36:8443?security=reality&encryption=none&pbk=FdZlh9FC4ay9OGnKG6K_iNqhz1I3tWDfNZhxrDYuQl8&headerType=none&fp=firefox&type=tcp&flow=xtls-rprx-vision&sni=nl8.zelviroi.org&sid=7da3ba09a037e956#MyVPN_3",
    "vless://fbe22815-0718-4eae-816f-e91c67d15b54@191.217.215.186:2053?encryption=none&flow=xtls-rprx-vision&security=tls&sni=191.217.215.186&fp=chrome&type=tcp&headerType=none#MyVPN_4",
    "trojan://ca71cf46-cebd-42f1-8c1f-42f60dac6246@https://catcat321.com",
    "trojan://e0d44ae7-cb7d-4acc-a8c0-9861a6f5eaad@51.91.11.29:80?security=tls&sni=namayesh.com#MyVPN_6"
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
                    if not line.startswith(("vless://", "trojan://", "ss://")):
                        continue
                    if "mlkem" in line:
                        continue
                    base_part = line.split("#")[0].strip()
                    if " " in base_part or len(base_part) < 25:
                        continue
                    if base_part not in seen:
                        seen.add(base_part)
                        links.append(f"{base_part}#MyVPN_{len(links)+1}")
                    if len(links) >= 45:
                        break
        except Exception as e:
            print(f"Skip {url}: {e}")
        if len(links) >= 45:
            break

    if not links:
        links = BACKUP_LINKS

    payload = "\n".join(links)
    encoded = base64.b64encode(payload.encode("utf-8")).decode("utf-8")
    with open("sub.txt", "w", encoding="utf-8") as f:
        f.write(encoded)

if __name__ == "__main__":
    main()
