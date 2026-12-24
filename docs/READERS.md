# GenKiMin EB Garamond 閱讀器安裝指南

[回到下載表](../README.md#standard) · [English](READERS.en.md) · [決策圖](choose-zh.png)

本頁說明 **EPUB、TXT 等書籍的正文字型**。查核日期為 2026-12-24。不同版本、地區或分支可能改變支援格式。先看裝置「關於」或「系統資訊」，若使用 Android，請看實際開書的 App。

## Witch(hunt) Reader 2.58

**X3、X4、X4 Classic、X4 Pro 都建議先用 [精簡 TTF](../README.md#standard) 那一列的 X3 包。** 例如 `GenKiMinEBGaramond-TW-X3.zip`。X3 是最初的測試機型，這包裝的是普通 TTF，沒有綁定面板解析度。想用原生西文斜體，或是 TTF 沒列出來，可以改用一包 CPFont v4。Medium 也有獨立 CPFont 可選。

| 機型 | 硬體 | 選檔時的差異 |
|---|---|---|
| X3、X4 | ESP32-C3，沒有 PSRAM | 共用同一套韌體映像。先試一組 Regular＋Bold，避免一次放入四個大型 TTF。 |
| X4 Classic（X4C）、X4 Pro | ESP32-S3，8 MB PSRAM | 若要四種 TTF 樣式，可另試一個加粗家族。能否載入仍取決於韌體的字型空間及可映射頁數。 |
| BOOX Picco、Murphy M3、EEGO Reader A4、LilyGo T5S3 Pro | 對應的 S3 版本有 PSRAM | 只在安裝本韌體時沿用以上建議。未以這些裝置實測本字型。 |

[各機型硬體](https://github.com/jpirnay/witchhunt-reader/blob/2.58/docs/contributing/board-support.md)不同，但 [TTF 掃描器](https://github.com/jpirnay/witchhunt-reader/blob/2.58/lib/EpdFont/SdCardFontRegistry.cpp#L131-L145)都會檢查家族是否放得下。[字型儲存區](https://github.com/jpirnay/witchhunt-reader/blob/2.58/lib/hal/FlashArea.cpp)可能來自 Flash 分割區，也可能由 PSRAM 提供。記憶卡還有空間，仍可能載不進完整家族。詳見[主機測試與限制](BUILD.md#mapping-test)。

## CrossPoint 2.1.0

- **X3、X4** 請用 [CPFont](../README.md#standard)。初次想試加粗可用 `GenKiMinEBGaramond-TW-K10-CPFont.zip`，想看原始字重則選 `GenKiMinEBGaramond-TW-Original-CPFont.zip`。這兩台的標準版本不會掃描 TTF，檔名有 X3 的精簡包也一樣。
- **X4 Classic、X4 Pro** 的標準版本啟用了外部記憶體，可選 Original.zip。先試 Regular，需要時再加入 Bold、Italic、BoldItalic。想直接試加粗可選 Emboldened.zip。這些機型也可用 CPFont。
- **其他機型或自行編譯的版本** 請確認是否[啟用向量字型](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/lib/EpdFont/VectorFontSupport.h)。[機型設定](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/platformio.ini)中的 `BOARD_HAS_PSRAM` 是判斷依據。沒有啟用時，先核對是否接受 [CPFont v4](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/lib/EpdFont/SdCardFont.h#L21-L28)。

依[官方安裝說明](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/docs/sd-card-fonts.md)，在 Settings → Reader → Font Family 選取。選單字型另需 8、10、12 pt，本專案的 CPFont 從 10 pt 起，請在書籍閱讀設定中找。

## 如何複製到卡上

以下適用於上述兩套韌體。先解壓縮，從裡面挑一個家族資料夾放進記憶卡根目錄的 `/fonts/`。以 TW、K10 為例，兩種方式擇一。

- **精簡 TTF**　`/fonts/GenKiMinEBGaramondTW-K10/` 內直接放 `GenKiMinEBGaramondTW-K10-Regular.ttf` 和 `GenKiMinEBGaramondTW-K10-Bold.ttf`。
- **CPFont**　同一層直接放 `GenKiMinEBGaramondTW-K10_10.cpfont` 至 `GenKiMinEBGaramondTW-K10_18.cpfont`。每個字級包含四種樣式。

重新啟動後，在閱讀設定選家族。找不到時先檢查是否多包了一層 ZIP 名稱的資料夾。切換格式前先將舊家族移回電腦，避免殘留斜體或同名 CPFont 優先載入。若仍顯示舊版，檢查隱藏目錄，兩者都會查 `/.fonts/`，[Witch(hunt) 還會優先查](https://github.com/jpirnay/witchhunt-reader/blob/2.58/lib/EpdFont/SdCardFontRegistry.h#L51-L59) `/.crosspoint/fonts/`。Witch(hunt) 若顯示 Emergency mode，可參考[韌體診斷](https://github.com/jpirnay/witchhunt-reader/blob/2.58/docs/user-guide/troubleshooting-and-limitations.md)，先試 CPFont。

<a id="stock"></a>
## 閱星曈原廠韌體

請按[官方更新公告](https://xtcloud.xteink.com/zh-hant/firmware-updates)核對自己的機型和版本。特別是 X4 Classic、X4 Pro，舊版規格與新版韌體的閱讀字型格式可能不同。

- **支援 TTF，例如甘草（XT Licorice）**　下載 [TTF 原版](../README.md#standard)，解壓後取出 `GenKiMinEBGaramondTW-Regular.ttf`，依該版本的閱讀字型匯入方式安裝。想用 K10 則從加粗包取出 `GenKiMinEBGaramondTW-K10-Regular.ttf`。
- **只列 BIN 或 XTF**　[X3](https://www.xteink.com/products/xteink-x3)、X4 與部分[舊版 X4 Pro](https://www.xteink.com/blogs/product/x4-pro-faq-specs-support) 可能遇到。這兩種格式都沒有現成 ZIP。先取出上面的 TTF，交給 [XT-Cloud 字型製作](https://xtcloud.xteink.com/zh-hant/tools/font-maker)，依機型選擇支援的閱讀格式及字級，確認繁中字元集後再匯入。改副檔名無法轉檔。XTSF 是系統介面字型。

## 其他韌體與軟體

- [CrossMux](https://github.com/ryokun6/crossmux/blob/1532d9af17931c0b4038d82f6e26c2b9fc276580/README.md) 的 X3／X4 版本若使用 [CPFont v4](https://github.com/ryokun6/crossmux/blob/1532d9af17931c0b4038d82f6e26c2b9fc276580/lib/EpdFont/SdCardFont.h)，可先試一包 CPFont，放在 `/fonts/`。本專案只核對格式版本。
- [MicroReader](https://github.com/CidVonHighwind/microreader/blob/a4adfdb9a37b83bcb724cac3dc8990f335b49e8a/README.md) 使用 `.mfb`。下載 TTF 後以其 Font Generator 轉換，確認字元範圍涵蓋書中繁體中文。未驗證完整 CJK 字庫能否轉入。
- [KOReader](https://koreader.rocks/user_guide/) 可將 TTF 家族放進 KOReader 的字型目錄，常見位置為 `koreader/fonts/`。使用 [Vertical Read 補丁](https://github.com/plateaukao/koreader_patch_vertical_read) 將整頁順時針旋轉 90° 時才選 [Vertical TTF](../README.md#vertical)。
- **Android 小型閱讀器**（例如 BOOX Palma）請按 App 的功能選擇。[Readest](https://readest.com/docs/customization) 可匯入 TTF。若 App 僅能選內建字型，這些 ZIP 無法直接使用。一般直排請用普通版，遇到書內指定字型時再查看 App 的排版覆寫設定。
