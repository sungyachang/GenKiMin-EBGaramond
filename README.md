# GenKiMin EB Garamond

**繁體中文** · [English](README.en.md) · [下載 v1.1.0](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/tag/v1.1.0) · [建置與驗證](docs/BUILD.md)

把源起明體與 EB Garamond 放進同一套閱讀字型。中文段落裡的英文書名、數字和斜體引文都能使用 EB Garamond，中文則保留源起明體的筆形與行高。

![海邊的信，Letters by the Sea。繁體中文與 EB Garamond 斜體混排](docs/reading.png)

> **v1.1.0 更新**　K05、K10、K15 的粗體與粗斜體也會跟著正文加粗。升級時請整組替換同名家族。Original 與 Medium 無須更新。

## 該下載哪個 ZIP？

**先確認你用哪套韌體或閱讀 App。** 同一台 X4，用 Witch(hunt) Reader 可選 X3 精簡版，用 CrossPoint 則要用 CPFont。X4 Classic 和 X4 是不同機型。請在「關於」或「系統資訊」查看名稱和版本。

下表提供普通版，適用於橫排及軟體原生直排。喜歡臺灣常見字形可先選 **TW 月版**，偏好傳統鉛字風格請選 **TC 丹版**。[比較字形](#forms)

| 韌體或 App | 機型或需求 | TW 月版 | TC 丹版 |
|---|---|---|---|
| Witch(hunt) Reader 2.58 | X3、X4、X4 Classic、X4 Pro | [X3 精簡版](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-X3.zip) | [X3 精簡版](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-X3.zip) |
| Witch(hunt) Reader 2.58 | TTF 載不進去，或需要完整四樣式 | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-K10-CPFont.zip) | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-K10-CPFont.zip) |
| CrossPoint 2.1.0 | X3、X4，或未啟用外部記憶體 | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-K10-CPFont.zip) | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-K10-CPFont.zip) |
| CrossPoint 2.1.0 | X4 Classic、X4 Pro，已啟用 PSRAM | [原版 TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-Original.zip) | [原版 TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-Original.zip) |
| CrossMux（支援 v4） | X3、X4 | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-K10-CPFont.zip) | [K10 CPFont](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-K10-CPFont.zip) |
| 閱星曈原廠 | 閱讀字型支援 TTF，例如甘草韌體 | [原版 TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-Original.zip) | [原版 TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-Original.zip) |
| 閱星曈原廠 | 只接受 BIN 或 XTF | [需轉檔](docs/READERS.md#stock) | [需轉檔](docs/READERS.md#stock) |
| KOReader、Readest、其他支援 TTF 的 App | 一般閱讀，含原生 Medium | [原版 TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-Original.zip) | [原版 TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-Original.zip) |
| 支援 TTF 的閱讀器或 App | 想比較 K05、K10、K15 和西文斜體 | [加粗 TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-Emboldened.zip) | [加粗 TTF](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-Emboldened.zip) |

**檔名中的 X3 代表精簡 TTF 包**，含原版與三種加粗版，每個家族只留 Regular 和 Bold。CPFont 連結先選中等加粗的 K10，想要原版、Medium 或其他字重請看[完整下載表](#standard)。使用 KOReader Vertical Read 等整頁順時針旋轉流程才選 [Vertical](#vertical)。

[各機型安裝、其他韌體與疑難排解](docs/READERS.md) · [開啟決策圖](docs/choose-zh.png)

<details>
<summary>展開下載決策圖</summary>

![依韌體及機型選擇精簡 TTF、CPFont、一般 TTF 或轉檔，再選字形和排版](docs/choose-zh.png)

</details>

<a id="forms"></a>
## 比較字形

TW（月版）採用臺灣常見的現代寫法。TC（丹版）保留傳統鉛字印刷風格。兩種都是繁體字，試著比較下圖「青」的下半部與「者」的一點。

![TW 與 TC 的青、清、者、直、真、令、為、龍](docs/forms.png)

## 字重與樣式

![原版、K05、K10、K15 與 Medium 的中英文比較](docs/weights.png)

- **Original** 收錄 Regular、Medium、Bold 和各自的西文斜體，共六個 TTF。中文在斜體樣式中不會傾斜。
- **K05、K10、K15** 約對應 KOReader 的 +½、+1、+1½。各級距都從原始輪廓加粗，字元前進寬度會略增，可能改變換行。
- **Medium** 直接使用兩套來源字型的原生 Medium。雖然 K10 和 Medium 的目標字重都是 500，字腔、筆畫與間距仍有差異。建議在平常使用的字級比較兩者。

**v1.1.0 的字重對照**

![TW 版四種樣式從原始到 K15 的中英文比較](docs/styles.png)

| 樣式 | 原始字重 | K05 | K10 | K15 |
|---|---:|---:|---:|---:|
| Regular / Italic | 400 | 450 | 500 | 550 |
| Bold / Bold Italic | 700 | 750 | 800 | 850 |

以 K10 為例，正文從 Regular 加粗至 500，粗體從原始 Bold 加粗至 800，兩款斜體也各自從對應的原始斜體加粗。表中數值為 TTF 標示的字重。完整 TTF 與 CPFont 都含四種樣式，X3 精簡 TTF 只含 Regular 和 Bold。TW、TC 與兩款 Vertical 都適用。Original 和 Medium 維持原樣。

<a id="standard"></a>
## 普通版下載

每個連結都是獨立的 ZIP。使用原生直排時請優先選普通版 TTF，直排標點和字形替換仍取決於閱讀軟體。

| 下載項目 | TW 月版 | TC 丹版 |
|---|---|---|
| TTF · 原版 | [ZIP · 54.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-Original.zip) | [ZIP · 54.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-Original.zip) |
| TTF · 加粗版 | [ZIP · 111.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-Emboldened.zip) | [ZIP · 111.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-Emboldened.zip) |
| TTF · X3 精簡版 | [ZIP · 74.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-X3.zip) | [ZIP · 74.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-X3.zip) |
| CPFont · 原版 | [ZIP · 138.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-Original-CPFont.zip) | [ZIP · 138.1 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 140.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-Medium-CPFont.zip) | [ZIP · 140.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 142.9 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-K05-CPFont.zip) | [ZIP · 142.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 146.1 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-K10-CPFont.zip) | [ZIP · 145.9 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 145.6 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TW-K15-CPFont.zip) | [ZIP · 145.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TC-K15-CPFont.zip) |

<a id="vertical"></a>
## Vertical 預旋轉版

這組字型為 [KOReader Vertical Read 補丁](https://github.com/plateaukao/koreader_patch_vertical_read) 的排版方式製作。中文字形已先逆時針旋轉 90°，並換用直排標點。程式把橫排頁面順時針轉回 90° 後，中文正立，英文側排。若你看到整行中文字側倒，請切回普通版。

![TW 與 TC 預旋轉版在整頁轉向後的示意，包含引號、破折號及側排英文](docs/vertical.png)

上圖由實際 TTF 排字後旋轉，屬於軟體模擬。**KOReader 請下載 TTF。** 下表的 X3 和 CPFont 為實驗用，只有在閱讀器提供相同的整頁旋轉流程時才適用。單純切換螢幕方向或開啟原生直排，通常不需要這些版本。

| 下載項目 | TW 月版 | TC 丹版 |
|---|---|---|
| TTF · 原版 | [ZIP · 54.6 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TWVertical-Original.zip) | [ZIP · 54.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TCVertical-Original.zip) |
| TTF · 加粗版 | [ZIP · 111.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TWVertical-Emboldened.zip) | [ZIP · 111.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TCVertical-Emboldened.zip) |
| TTF · X3 精簡版 | [ZIP · 74.0 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TWVertical-X3.zip) | [ZIP · 74.1 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TCVertical-X3.zip) |
| CPFont · 原版 | [ZIP · 137.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TWVertical-Original-CPFont.zip) | [ZIP · 137.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TCVertical-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 139.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TWVertical-Medium-CPFont.zip) | [ZIP · 139.0 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TCVertical-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 141.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TWVertical-K05-CPFont.zip) | [ZIP · 141.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TCVertical-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 144.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TWVertical-K10-CPFont.zip) | [ZIP · 144.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TCVertical-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 145.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TWVertical-K15-CPFont.zip) | [ZIP · 145.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/GenKiMinEBGaramond-TCVertical-K15-CPFont.zip) |

## X3 中英混排閱讀模擬

用《雨後的書店》的同一段中英對話，比較 **Regular、K05、K10、K15**。留意第一行的「裡」在哪裡換行，再看英文 *Coffee* 的雙 f 和 *sea* 的字腔。

每頁為 **528 × 792 像素**，使用 X3 版 TTF、16 pt、雙階段抗鋸齒（Two-pass）與一般濃度（Normal）。正文由 Witch(hunt) Reader 光柵化器繪製，頁尾沿用 X3 截圖。實機的換行和灰階可能略有差異。[模擬方法](docs/BUILD.md#x3-preview)

### TW 月版

![GenKiMin EB Garamond TW 月版 的四種字重全頁比較](docs/x3/tw.png)

原尺寸 · [Regular](docs/x3/tw/regular.png) · [K05](docs/x3/tw/k05.png) · [K10](docs/x3/tw/k10.png) · [K15](docs/x3/tw/k15.png)

### TC 丹版

![GenKiMin EB Garamond TC 丹版 的四種字重全頁比較](docs/x3/tc.png)

原尺寸 · [Regular](docs/x3/tc/regular.png) · [K05](docs/x3/tc/k05.png) · [K10](docs/x3/tc/k10.png) · [K15](docs/x3/tc/k15.png)

## 安裝與限制

以下記憶卡路徑適用於 Witch(hunt) Reader 與 CrossPoint。請先解壓縮，其他系統請看[分機型說明](docs/READERS.md)。

- **TTF**　解壓縮後安裝需要的字型，或依閱讀器的方式匯入。部分系統會把 Medium 列成獨立家族。原版有完整六種樣式，加粗包有三個家族各四種樣式。
- **X3 精簡版**　每包包含原版及三套加粗版，各保留 Regular 和 Bold，以減少載入所需的資源。請將選定的家族資料夾複製到記憶卡的 `/fonts/`。精簡版與完整版的字元集相同。
- **CPFont v4**　每包一種家族，10 到 18 pt 每級 1 pt，每個字級有四種樣式。Medium 包使用 Medium 和 Medium Italic 作為正文與斜體。請保留家族資料夾，例如 `/fonts/GenKiMinEBGaramondTW-K10/GenKiMinEBGaramondTW-K10_16.cpfont`。同名家族請擇一安裝 TTF 或 CPFont。重新啟動閱讀器後選取字型。
- **實機測試**　已在搭載 Witch(hunt) Reader 的 XTEINK X3 上確認字型可正常顯示。
- **相容性**　Witch(hunt) Reader 的主機版能載入 X3 字型組合和 CPFont。TTF 光柵化器可能略過少數複雜字，例如 Original 的「龘」。CPFont 有這個字的點陣，但部分西文連字與 OpenType 功能會受限。CrossPoint Reader 的建議依據為韌體原始碼與 v4 格式檢查，尚未實機驗證。
- **檔案驗證**　可用 [SHA256SUMS](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.1.0/SHA256SUMS) 核對檔案。GitHub 自動產生的 Source code 只含程式和文件，字型請從上表下載。

## 來源與授權

感謝 But Ko 的[源起明體 GenKiMin2 2.000](https://github.com/ButTaiwan/genyo-font)、[EB Garamond 1.003](https://github.com/octaviopardo/EBGaramond12) 的作者群與 [Witch(hunt) Reader](https://github.com/jpirnay/witchhunt-reader) 的轉換工具。加粗由 [font-embolden](https://github.com/sungyachang/font-embolden) 完成。合併與驗證工具由 OpenAI Codex 協助開發。

字型採用 [SIL Open Font License 1.1](OFL.txt)。分享時請保留授權及著作權聲明，遵守保留名稱規定，不得單獨販售字型。

[姊妹專案 GenKiMin Alegreya](https://github.com/sungyachang/GenKiMin-Alegreya) · [回報問題](https://github.com/sungyachang/GenKiMin-EBGaramond/issues)
