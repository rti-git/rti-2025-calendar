# Rti 2025 臺灣聲音記憶桌曆 The Sounds of Taiwan

原站 2025calendar.rti.org.tw 的靜態重製版。

- `data/months.json`：12 個月的標題與文案
- `audio/<jan..dec>.mp3`：每月音檔
- `images/`：首頁大圖、月份插畫、桌布預覽（`wallpapers/`）與下載原檔（`wallpapers/download/`）
- `python build.py`：依 months.json 重新產生 `index.html` 與 `month/1..12/index.html`
- `python serve.py`：本機預覽（http://localhost:8770，支援音檔拖曳進度）
- `assets/base.css`、`home.css`、`month.css`：取自原站樣式，HTML class 名稱沿用原站，排版比例與原站一致

## 正式網址：https://2025calendar.rti.org.tw/

- CloudFront 分配 `E9ZITBD4V4O6G`（doq0dlhll26jf.cloudfront.net），來源為 GitHub Pages `rti-git.github.io/rti-2025-calendar`
- 憑證沿用 us-east-1 的 `*.rti.org.tw`（ACM，自動續期）
- `infra/cloudfront-trailing-slash.js`（僅存本機，不推上 GitHub）：CloudFront Function，替沒有結尾斜線的目錄網址補斜線，避免被 GitHub Pages 轉到 github.io
- `infra/cloudfront-distribution.json`（僅存本機）：建立分配用的設定
- `infra/route53-cutover.json`（僅存本機）：DNS 切換紀錄（原本是 CNAME `cname.vercel-dns.com`）
- 推送到 GitHub 後，CloudFront 依 GitHub Pages 的快取標頭（約 10 分鐘）更新；要立即生效可執行
  `aws cloudfront create-invalidation --distribution-id E9ZITBD4V4O6G --paths "/*"`
