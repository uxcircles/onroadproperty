# 道屋物業 On Road Property · 概念網站（UX CIRCLES）

這是 UX CIRCLES 為曼徹斯特地產代理「道屋物業 On Road Property」製作的**非官方重新設計概念網站**。官方網站是 <https://www.onroadproperty.co.uk/>。每一頁頂部都有概念橫額，頁腳也有「非官方概念設計：UX CIRCLES」字句。全站設有 `noindex`，`robots.txt` 禁止搜尋引擎收錄。

- 線上版：<https://uxcircles.github.io/onroadproperty/>（中文）、<https://uxcircles.github.io/onroadproperty/en/>（English）
- 語言：繁體中文（香港用語）在 `/`，英文在 `/en/`，與官方網站結構相同

## 頁面

| 檔案 | 內容 |
| --- | --- |
| `index.html` | 主頁：地圖首屏（29 個樓盤）、買／賣／發展商、Kim 睇樓四重點、近期樓盤、YouTube、客人評語、WhatsApp 表格 |
| `buy.html` | 物業搜尋服務、買家收費、全部樓盤（可篩選放售中／已售） |
| `sell.html` | 放盤包括、14 日／1%／£0、放盤相片、免費估價表格 |
| `developers.html` | 發展商合作、合作發展商名單 |
| `checks.html` | 「睇樓清單」：十五項官方查詢連結，可逐項剔選（只存在使用者瀏覽器） |
| `about.html` | Kim Wong 及公司理念、註冊資料 |
| `privacy.html`、`accessibility.html`、`404.html` | 私隱聲明草稿、無障礙聲明、找不到頁面（「此路不通」路牌） |

## 如何修改

所有頁面由 `_build/pages.py` 產生，資料（電話、樓盤、發展商）在 `_build/data.py`。每段文字寫成 `L(英文, 中文)`。

```bash
python3 _build/pages.py && python3 _build/fonts.py   # 改了中文字之後要重跑 fonts.py
```

改 CSS／JS 後請把 `pages.py` 的 `V` 加一，避免手機讀到舊檔。地圖顏色在 `assets/map.js` 頂部的 `C`。

## 設計概念

- **標誌元素**：Kim 自稱「睇樓師」，最喜歡找出間屋的問題告訴客人。配合公司珊瑚紅「ON ROAD」圓牌，把圓牌當成路上的標記：地圖上每個圓牌就是一間 Kim 睇過的屋。圓牌也出現在頁首、圖釘、favicon、手機底欄及「1–4」睇樓重點；頁首下方及頁腳是道路中線虛線；404 頁是「此路不通」路牌。
- **首屏類型**：`map-led`。整個首屏是英格蘭西北部地圖，標出官方「買家專頁」的 29 個樓盤（放售中為珊瑚紅，已售為啡色），右下卡片輪流顯示放售中樓盤的相片及價錢。之前三個物業網站（JoyHome、Withyou、UKPM）都是左文右拱形相片，這次刻意不同。
- **字體**：Jost（標題；接近官方「ON ROAD PROPERTY」的幾何無襯線字標）、Albert Sans（英文內文）、Noto Sans TC（中文）。Jost 曾用於 Da Mario，因為與他們的字標相近所以保留。
- **顏色**：珊瑚紅 `#FF5757`（標誌）、深啡 `#2E2620` 及啡 `#5C4F45`（官方網站頁腳）、赭色 `#A0692E`（官方聯絡區）、米白 `#FBF6EF`。按鈕用較深的 `#C4312B` 以符合對比度。
- **標題**：「專挑毛病的睇樓師」／“The estate agent who looks for faults first”
- **圖片**：全部用官方網站上他們自己拍的樓盤相片（未用官方網站上的 AI 生成圖）。

## 需要道屋物業確認的地方

1. **樓盤與相片的對應**：按官方買家專頁的排列次序及檔名（wa5a、bl8a、m24a…）配對，部分已售樓盤找不到對應相片，以郵區圓牌代替。放售狀態以 2026 年 12 月官方網站為準。
2. **代尋其他樓盤收費**：官方中文頁寫「£2,0000起」，數字有誤，概念網站暫寫「定額收費，按搜尋需要報價」。
3. **電話**：英文頁用 0161 938 3579，中文頁用 07391 212922；概念網站兩個都列出（WhatsApp 用手提號碼）。
4. **佣金**：英文頁「from 1% + VAT」，中文頁「低至成交價 1%」，概念網站統一寫「1% + VAT」。
5. **客人評語英文版**：官方英文頁的評語是機器翻譯（例如把「隔山買牛」譯成 “buying cattle from across the mountain”），概念網站由 UX CIRCLES 重新翻譯並註明。
6. **私隱聲明**為草稿，需要公司審閱。
7. 地圖上的位置是郵區中心點（postcodes.io），不是樓盤實際地址。

## 圖片來源

| 檔案 | 來源 | 授權 |
| --- | --- | --- |
| `home-*.webp`（25 張） | onroadproperty.co.uk 買家專頁 | 道屋物業自有 |
| `sell-*.webp`、`viewing-house.webp`、`for-sale-board.webp` | onroadproperty.co.uk 放盤頁 | 道屋物業自有 |
| `estate-aerial.webp` | onroadproperty.co.uk 主頁 | 道屋物業自有 |
| `estate-drone.webp` | onroadproperty.co.uk 放盤頁 | 道屋物業自有 |
| `manchester-street.webp` | onroadproperty.co.uk 理念頁 | 道屋物業自有 |
| `youtube-area-guide.webp` | YouTube「On Road 睇樓師」影片封面 | 道屋物業自有 |
| `apple-touch-icon.png` | 官方標誌 | 道屋物業自有 |

如道屋物業要求，以上相片可隨時移除或更換。

## 技術

純 HTML／CSS／JS，無框架。地圖用 MapLibre GL JS（`assets/vendor/maplibre/`，BSD）及 OpenFreeMap 圖磚；地圖載入前顯示鳥瞰相片。表格不設後台，會開啟預先填好內容的 WhatsApp。
