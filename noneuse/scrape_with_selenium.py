from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import json
import time

# Setup Chrome headless
options = Options()
options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

# ใช้ path ที่คุณวาง chromedriver
service = Service("D:\work\ProjectMine1\ProjectMine\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

# เปิด SteamDB
url = "https://steamdb.info/charts/"
driver.get(url)

# รอจนกว่าตารางจะโหลด (รอสูงสุด 10 วินาที)
try:
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "table-apps"))
    )
except Exception as e:
    print("โหลดตารางไม่สำเร็จ:", e)
    driver.quit()
    exit()

# ดึง HTML แล้วใช้ BeautifulSoup
html = driver.page_source
soup = BeautifulSoup(html, "html.parser")
driver.quit()

# หาตาราง
table = soup.find("table", {"id": "table-apps"})
if not table:
    print("ไม่พบตาราง table-apps")
    exit()

tbody = table.find("tbody")
rows = tbody.find_all("tr")

# ดึงข้อมูลที่ต้องการ
games = []

for row in rows:
    try:
        cols = row.find_all("td")
        game_name = cols[2].text.strip()
        total_players = cols[3].text.strip()
        current_players = cols[4].text.strip()
        genre = "N/A"  # SteamDB ไม่มี genre ในหน้านี้
        price = "N/A"  # SteamDB ไม่มีราคาในหน้านี้
        discount = "N/A"

        games.append({
            "ชื่อเกม": game_name,
            "จำนวนผู้เล่นทั้งหมด": total_players,
            "จำนวนผู้เล่นตอนนี้": current_players,
            "ราคา": price,
            "ลดราคา": discount,
            "แนวเกม": genre
        })
    except Exception as e:
        print("พบข้อผิดพลาดในแถว:", e)

# บันทึกเป็น JSON
with open("game1.json", "w", encoding="utf-8") as f:
    json.dump(games, f, ensure_ascii=False, indent=4)

print("✅ บันทึกข้อมูลลง game1.json แล้ว")
