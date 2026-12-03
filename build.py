"""產生靜態網頁：python build.py
讀取 data/months.json，輸出 index.html 與 month/1..12/index.html。
音檔放在 audio/<jan|feb|...>.mp3，存在才會顯示播放器；加入音檔後重新執行即可。
HTML 結構與 class 名稱沿用原站，搭配 assets/base.css + home.css / month.css（取自原站樣式）保持相同排版比例。
"""
import hashlib
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
GA_ID = "G-XDE3PHY0TX"
months = json.loads((ROOT / "data/months.json").read_text(encoding="utf-8"))
by_id = {m["id"]: m for m in months}


def css_ver(name):
    return hashlib.md5((ROOT / "assets" / f"{name}.css").read_bytes()).hexdigest()[:8]


def find_file(folder, stem):
    hits = sorted((ROOT / folder).glob(stem + ".*"))
    return f"{folder}/{hits[0].name}" if hits else None


def footer(prefix):
    return f"""<section class="footer-section">
  <div class="footer flex flex-col items-center p-12 sm:px-16 lg:px-64 pt-8">
    <a href="https://www.rti.org.tw/" target="_blank" rel="noopener"><img src="{prefix}images/rti_logo.png" alt="Rti 中央廣播電臺"></a>
    <p><span>財團法人中央廣播電臺</span> <span>臺北市104中山區北安路55號</span> <span>TEL:886-2-28856168</span> <span>FAX:886-2-28855423</span></p>
    <p><span>本網站建議使用</span><span>Chrome、Firefox、Edge、Safari等</span><span>電腦或行動裝置瀏覽器，</span><span>本站不支援舊版IE瀏覽器。</span></p>
  </div>
</section>"""


def page(title, body, prefix, css):
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="Rti 央廣 2025 臺灣聲音記憶桌曆 The Sounds of Taiwan">
<link rel="icon" href="{prefix}Rtin.ico">
<link rel="stylesheet" href="{prefix}assets/base.css?v={css_ver('base')}">
<link rel="stylesheet" href="{prefix}assets/{css}.css?v={css_ver(css)}">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());

  gtag('config', '{GA_ID}');
</script>
</head>
<body>
{body}
</body>
</html>
"""


def build_index():
    items = "\n".join(
        f"""    <div class="item"><a href="month/{m['id']}/">
      <img class="img" src="images/months/{m['month'].lower()}.jpg" alt="{escape(m['title'])} {escape(m['title_en'])}" loading="lazy">
      <p class="month_id">{escape(m['month_id'])}</p>
    </a></div>"""
        for m in months
    )
    body = f"""<div class="home">
  <div class="head">
    <img src="images/header.jpg" class="md:w-auto xl:w-screen" alt="2025 臺灣聲音記憶桌曆">
    <div class="head_content"><div class="content">
      <div class="content-h2"><h2>臺灣聲音記憶桌曆</h2><h2>The Sounds of Taiwan</h2></div>
      <p>Rti 央廣精選多年來收錄的臺灣庶民生活、民俗節慶、旅遊、人文自然聲音，首度推出有聲音的桌曆，作為Rti迎接97周年臺慶的獻禮。以臺灣溫暖的人情味和在地的聲音，陪伴您探索這片土地的自由與美好，共同迎向2025年精彩的每一天。</p>
      <p lang="en">Rti has carefully selected the sounds from everyday life in Taiwan, including folk festivals, travel, and the island’s rich cultural and natural heritage over the years. To celebrate Rti’s 97th anniversary, we proudly present our first-ever audio calendar. Let the warmth of Taiwan’s people and the unique local sounds accompany you as you explore the freedom and beauty of this land, welcoming each wonderful day of 2025 together.</p>
    </div></div>
  </div>
  <div class="cal">
{items}
  </div>
{footer("")}
</div>"""
    (ROOT / "index.html").write_text(page("「2025 CALENDAR」", body, "", "home"), encoding="utf-8")


def build_month(m):
    p = "../../"
    key = m["month"].lower()
    prev = by_id[12 if m["id"] == 1 else m["id"] - 1]
    nxt = by_id[1 if m["id"] == 12 else m["id"] + 1]
    pc = find_file("images/wallpapers", f"{key}_pc")
    mobile = find_file("images/wallpapers", f"{key}_mobile")
    # 預覽圖用示意圖，下載連結用真正的桌布原檔（沒有原檔就退回示意圖）
    pc_dl = find_file("images/wallpapers/download", f"{key}_pc") or pc
    mobile_dl = find_file("images/wallpapers/download", f"{key}_mobile") or mobile
    audio = find_file("audio", key)
    player = (
        f'<audio class="audio" controls preload="none" controlsList="nodownload" src="{p}{audio}">您的瀏覽器不支援音訊播放。</audio>'
        if audio
        else '<p class="audio-missing">（音檔準備中）</p>'
    )
    t = escape(m["title"])
    body = f"""<div class="cal-item"><div class="detail">
  <img src="{p}images/months/{key}.jpg" alt="{t}">
  <div class="main-item">
    <p class="month_id">{escape(m['month_id'])}</p>
    {player}
    <div class="head_box"><p>{t}</p><p>{escape(m['title_en'])}</p></div>
    <div class="main">
      <p>{escape(m['copywriting'])}</p>
      <p lang="en">{escape(m['copyen'])}</p>
    </div>
    <div class="download-buttons">
      <a class="pc" href="{p}{pc_dl}" download="Rti2025calendar_{m['month']}_pc{Path(pc_dl).suffix}">
        <img src="{p}{pc}" alt="{t} 桌機版桌布" loading="lazy">
        <p>桌機版下載<br>Desktop Wallpaper Download</p>
      </a>
      <a class="mobile" href="{p}{mobile_dl}" download="Rti2025calendar_{m['month']}_mobile{Path(mobile_dl).suffix}">
        <img src="{p}{mobile}" alt="{t} 手機版桌布" loading="lazy">
        <p>手機版下載<br>Mobile Wallpaper Download</p>
      </a>
    </div>
    <div class="pagination">
      <a class="polygon-left" href="{p}month/{prev['id']}/"><span class="text">{escape(prev['month_btn'])}</span><div class="white-circle"></div><div class="play-btn"><svg class="caret" viewBox="0 0 256 512" aria-hidden="true"><path fill="currentColor" d="M9.4 278.6c-12.5-12.5-12.5-32.8 0-45.3l128-128c9.2-9.2 22.9-11.9 34.9-6.9s19.8 16.6 19.8 29.6V384c0 12.9-7.8 24.6-19.8 29.6s-25.7 2.2-34.9-6.9l-128-128z"/></svg></div></a><a class="home" href="{p}">Home</a><a class="polygon-right" href="{p}month/{nxt['id']}/"><span class="text">{escape(nxt['month_btn'])}</span><div class="white-circle"></div><div class="play-btn"><svg class="caret" viewBox="0 0 256 512" aria-hidden="true"><path fill="currentColor" d="M246.6 278.6c12.5-12.5 12.5-32.8 0-45.3l-128-128c-9.2-9.2-22.9-11.9-34.9-6.9s-19.8 16.6-19.8 29.6V384c0 12.9 7.8 24.6 19.8 29.6s25.7 2.2 34.9-6.9l128-128z"/></svg></div></a>
    </div>
  </div>
</div></div>
{footer(p)}"""
    out = ROOT / "month" / str(m["id"])
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page(f"{m['month_id']}｜{m['title']}｜2025 CALENDAR", body, p, "month"), encoding="utf-8")


build_index()
for m in months:
    build_month(m)
print(f"built index + {len(months)} month pages")
