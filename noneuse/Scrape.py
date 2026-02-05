import requests
from bs4 import BeautifulSoup
import json

cookies = {
    'cf_clearance': 'Jxm0CRan0K37Rjug5u9mvl1rbWVpBZgvdnazf79OVWw-1743485233-1.2.1.1-GyJZ2nxnUVHN6d57Ui82sS78ta9nin2CRJ_NuVYoRZiNstMt8pD9zwgsD3pvIangQGkBwFl5Sqdyanc72WFlx298LEk.CKlaDTCLpJ1MUXYctUOdelQ.xQnA3trnsT_fURaaViB7ZGGuGYcT6og_cPS.1zoxDrJIeZf6GMDJ_hKKMKQjmQ5tLkR1VDdwLpNeUwS53h_R04QBx4dkI3pZM4V7uayNR86lnOHWxTYp454tUacZprsuRFqhNSxEX.TnlzUcQbHwsbL5ACKlqYrbhb0BDGBrMZn3X2sTMDph4eGCIu2.U9hZK4klDHxfseCSsvg1AXBNdQ1xqvO2asi0_S6OGEO1hBVgUt2RWI00zBOXNA_Xstqdyywbwu4oRNFDweG50ALy8wQDoPXvYSkazKUp4tyyw5xN9YxWwc_b2cY',
    '__Host-steamdb': '7739590-3c883a48cc7db623f3c1335571467409e8f394cc',
    '__Host-cc': 'th',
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

response = requests.get('https://steamdb.info/charts/', cookies=cookies, headers=headers)
soup = BeautifulSoup(response.content, "html.parser")

table = soup.find("table", {"id": "table-apps", "class": "table-products table-hover text-left dataTable"})

tbody = table.find("tbody")

game_rows = tbody.find_all("tr")

if len(game_rows) == 0:
    print("No game data found.")
else:
    print(f"Found {len(game_rows)} game rows.")

games = []

for row in game_rows:
    try:
        rank = row.find("td").text.strip()
        game_name = row.find_all("td")[2].find("a").text.strip()
        total_players = row.find_all("td")[3].text.strip()
        current_players = row.find_all("td")[4].text.strip()
        players_24h = row.find_all("td")[5].text.strip()

        games.append({
            "อันดับ": rank,
            "ชื่อเกม": game_name,
            "จำนวนผู้เล่นทั้งหมดในทุกช่วงเวลา": total_players,
            "จำนวนผู้เล่นตอนนี้": current_players,
            "จำนวนผู้เล่นใน 24 ชั่วโมงนี้": players_24h,
            "แหล่งข้อมูล": 'steamdb'
        })
    except Exception as e:
        print(f"Error processing row: {e}")

if games:
    for game in games:
        print(game)

with open("game_steamdb.json", "w", encoding="utf-8") as json_file:
    json.dump(games, json_file, ensure_ascii=False, indent=4)

print("Data saved")