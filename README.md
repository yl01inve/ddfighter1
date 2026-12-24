# DDFIGHTER 1 — 雙截龍 對戰（FC／紅白機）

任天堂紅白機（NES）原創格鬥遊戲。**NROM / Mapper 0**：32KB PRG + 8KB CHR-ROM，無 mapper、無擴充音源、無卡帶 RAM。

玩法沿用《斬魂 ZANKON》（ORGFCSF001_Claude）的格鬥系統，但角色全部換成**自雙截龍一代（NES）ROM 直接抽出的真實點陣圖**。

## 線上試玩
- **https://yl01inve.github.io/ddfighter1/demo/**
- 本機：`python3 -m http.server -d docs/demo 8000` 後開 http://localhost:8000/

## 畫面

| 標題畫面 | 選人畫面 |
|---|---|
| ![標題](docs/title.png) | ![選人](docs/select.png) |

| 對戰（BILLY vs WILLIAMS） | 雙 CPU 對打（BILLY vs JIMMY） |
|---|---|
| ![對戰](docs/fight.png) | ![CPU 對戰](docs/cpu.png) |

四張雙截龍街道場景（夜／夕陽／藍夜／暴風）：

![關卡場景](docs/stages.png)

## 角色
四名角色，全部是雙截龍一代 NES 版真實精靈（以 OAM + CHR + 調色盤還原）：

| 角色 | 來源 | 外觀 |
|---|---|---|
| BILLY | 玩家 Billy Lee | 棕髮＋藍褲 |
| JIMMY | Billy 換色（雙截龍慣例） | 棕髮＋紅褲 |
| WILLIAMS | 混混敵人精靈 | 藍髮＋藍褲 |
| ROWPER | 混混敵人精靈 | 藍髮＋紅褲 |

> 關底大型魔王（Abobo／Willy）在無敵化之前無法於原版關卡穩定取得，故未收錄；容量與抽取限制下採同型敵人換色。

## 操作
| 操作 | 指令 |
|---|---|
| 移動／跳／蹲 | 十字鍵 |
| 衝刺／後撤 | 連按兩下前／後 |
| 防禦 | 按住後（下段招需蹲防，空中招需站防） |
| 輕攻／重攻／下段 | A／前+A／下+A |
| 突刺／掃腿／投技 | B／下+B／貼身 前+B |
| 指令技 | 按下，接著 前+A（氣功）／後+B（突進） |
| 超必殺 | 怒氣全滿時 A+B |

模式：1P 對 CPU、雙人對打、雙 CPU 對打。標題閒置約 13 秒進入自動展示。
網頁鍵盤：方向鍵移動，K／空格＝A、J＝B、Enter＝START、Shift＝SELECT；支援手把。

## 建置與測試
需要 cc65、Python 3 + Pillow、Node.js。
```
npm install
make        # 產生 ddfighter1.nes 並複製到 docs/demo/
node tools/test.js   # 自動測試：模式、每一招、16 組對戰、掉幀與 vblank 預算
```

## 美術
`tools/ddsprites.py` + `tools/assets/fighters/*.png`：由雙截龍一代 ROM 抽出的角色圖（每個 8x8 圖塊只用 3 色：黑框、膚色、衣色，由每名角色的 sprite 調色盤上色）。`tools/art.py` 將它們與程序產生的場景、字型、立繪一起編成 8KB CHR-ROM 與資料表。

## 授權
GPL-3.0（須保留署名，見 NOTICE）。雙截龍（Double Dragon）為 Technōs Japan 之作品，本作為非官方致敬，角色圖僅供研究學習。模擬器核心為 jsnes（Apache-2.0）。
