from flask import Flask, render_template
import requests
from bs4 import BeautifulSoup
import json

app = Flask(__name__)

def scrape_steamdb():
    url = "https://steamdb.info/charts/"
    
    cookies = {
         'cf_clearance': 'Nw_Hk2.938lkgQV6.T3EAl5ikkgoseGOZxfXsGoT1FI-1739174333-1.2.1.1-k8pbOhVly1mgsqY2zWLXkUCdbkZvVyd_8TupQQi1V1ndshMfh8c0kRBgymjETtQv.EMTYbdFBNRQHD1uNtwHSnMuuB0dJ9pMtgwQv7YEqvGCYCICoY2MHdJrXGXxS3WeNCTksTNB4oduz45GynnhUf5QWiKjx0FaGLsylD4ub0VXLwptNf3ZnhfpAY8hZWJ5uXlgJA93TEuyoaqSetK.OGdr.kE0n2eOOESeZpZ8zD4nF3DfiNjr5.exNy0JXywBYNRvcFIfF5iq_Um5ZTNFd.wPN8orl74f3K8KZbZ6BrTtQzfNfgt6NXmOZ2pJyKfczk7gbxe90T51x3tJ1jev9A',
        '__Host-steamdb': '7477039-4cfea51d95e8d2866590d053bacccdd707fe073f',
    }

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9,th;q=0.8,ku;q=0.7',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://steamdb.info/',
    'sec-ch-ua': '"Chromium";v="134", "Not:A-Brand";v="24", "Google Chrome";v="134"',
    'sec-ch-ua-arch': '"x86"',
    'sec-ch-ua-bitness': '"64"',
    'sec-ch-ua-full-version': '"134.0.6998.179"',
    'sec-ch-ua-full-version-list': '"Chromium";v="134.0.6998.179", "Not:A-Brand";v="24.0.0.0", "Google Chrome";v="134.0.6998.179"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"19.0.0"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36',
    # 'cookie': 'cf_clearance=Jxm0CRan0K37Rjug5u9mvl1rbWVpBZgvdnazf79OVWw-1743485233-1.2.1.1-GyJZ2nxnUVHN6d57Ui82sS78ta9nin2CRJ_NuVYoRZiNstMt8pD9zwgsD3pvIangQGkBwFl5Sqdyanc72WFlx298LEk.CKlaDTCLpJ1MUXYctUOdelQ.xQnA3trnsT_fURaaViB7ZGGuGYcT6og_cPS.1zoxDrJIeZf6GMDJ_hKKMKQjmQ5tLkR1VDdwLpNeUwS53h_R04QBx4dkI3pZM4V7uayNR86lnOHWxTYp454tUacZprsuRFqhNSxEX.TnlzUcQbHwsbL5ACKlqYrbhb0BDGBrMZn3X2sTMDph4eGCIu2.U9hZK4klDHxfseCSsvg1AXBNdQ1xqvO2asi0_S6OGEO1hBVgUt2RWI00zBOXNA_Xstqdyywbwu4oRNFDweG50ALy8wQDoPXvYSkazKUp4tyyw5xN9YxWwc_b2cY; __Host-steamdb=7739590-3c883a48cc7db623f3c1335571467409e8f394cc; __Host-cc=th',
    }

    response = requests.get(url, cookies=cookies, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    table = soup.find("table", {"id": "table-apps"})
    if not table:
        return []

    games = []
    for row in table.tbody.find_all("tr"):
        try:
            columns = row.find_all("td")
            games.append({
                "อันดับ": columns[0].text.strip(),
                "ชื่อเกม": columns[2].text.strip(),
                "จำนวนผู้เล่นทั้งหมดในทุกช่วงเวลา": columns[3].text.strip(),
                "จำนวนผู้เล่นตอนนี้": columns[4].text.strip(),
                "จำนวนผู้เล่นใน 24 ชั่วโมงนี้": columns[5].text.strip()
            })
        except Exception as e:
            print(f"Error parsing row: {e}")
    
    # ✅ บันทึกเป็น JSON ไฟล์ชื่อ game1.json
    try:
        with open("game1.json", "w", encoding="utf-8") as f:
            json.dump(games, f, ensure_ascii=False, indent=4)
        print("✅ บันทึกข้อมูลลง game1.json แล้ว")
    except Exception as e:
        print(f"❌ ไม่สามารถบันทึก JSON ได้: {e}")
    
    return games

@app.route('/')
def index():
    data = scrape_steamdb()
    return render_template("index.html", games=data)

if __name__ == '__main__':
    app.run(debug=True)
