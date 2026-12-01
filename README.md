# Rti 2025 臺灣聲音記憶桌曆 The Sounds of Taiwan

原站 2025calendar.rti.org.tw 的靜態重製版。

- `data/months.json`：12 個月的標題與文案
- `audio/<jan..dec>.mp3`：每月音檔
- `images/`：首頁大圖、月份插畫、桌布預覽（`wallpapers/`）與下載原檔（`wallpapers/download/`）
- `python build.py`：依 months.json 重新產生 `index.html` 與 `month/1..12/index.html`
- `python serve.py`：本機預覽（http://localhost:8770，支援音檔拖曳進度）
- `assets/base.css`、`home.css`、`month.css`：取自原站樣式，HTML class 名稱沿用原站，排版比例與原站一致
