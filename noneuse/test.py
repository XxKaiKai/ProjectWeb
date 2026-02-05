import requests
from bs4 import BeautifulSoup
import json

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
    'sec-ch-ua': '"Not(A:Brand";v="99", "Google Chrome";v="133", "Chromium";v="133"',
    'sec-ch-ua-arch': '"x86"',
    'sec-ch-ua-bitness': '"64"',
    'sec-ch-ua-full-version': '"133.0.6943.59"',
    'sec-ch-ua-full-version-list': '"Not(A:Brand";v="99.0.0.0", "Google Chrome";v="133.0.6943.59", "Chromium";v="133.0.6943.59"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"10.0.0"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36',
    # 'cookie': 'cf_clearance=Nw_Hk2.938lkgQV6.T3EAl5ikkgoseGOZxfXsGoT1FI-1739174333-1.2.1.1-k8pbOhVly1mgsqY2zWLXkUCdbkZvVyd_8TupQQi1V1ndshMfh8c0kRBgymjETtQv.EMTYbdFBNRQHD1uNtwHSnMuuB0dJ9pMtgwQv7YEqvGCYCICoY2MHdJrXGXxS3WeNCTksTNB4oduz45GynnhUf5QWiKjx0FaGLsylD4ub0VXLwptNf3ZnhfpAY8hZWJ5uXlgJA93TEuyoaqSetK.OGdr.kE0n2eOOESeZpZ8zD4nF3DfiNjr5.exNy0JXywBYNRvcFIfF5iq_Um5ZTNFd.wPN8orl74f3K8KZbZ6BrTtQzfNfgt6NXmOZ2pJyKfczk7gbxe90T51x3tJ1jev9A; __Host-steamdb=7477039-4cfea51d95e8d2866590d053bacccdd707fe073f',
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