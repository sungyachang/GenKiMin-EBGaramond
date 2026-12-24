# GenKiMin EB Garamond

**繁體中文** · [English](README.en.md) · [下載 v1.0.0](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/tag/v1.0.0) · [建置與驗證](docs/BUILD.md)

把源起明體與 EB Garamond 放進同一套閱讀字型。中文段落裡的英文書名、數字和斜體引文都能使用 EB Garamond，中文則保留源起明體的筆形與行高。

![海邊的信，Letters by the Sea。繁體中文與 EB Garamond 斜體混排](docs/reading.png)

## 該下載哪個 ZIP？

第一次試用，建議從臺灣常見的 TW 月版開始。一般橫排與原生直排都適用。

- **X3 搭配 Witch(hunt) Reader**　[下載 TW 精簡版](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-X3.zip)，一包就能比較原版、K05、K10、K15。每個家族只含 Regular 和 Bold。
- **電腦、閱讀 App 或一般 KOReader**　[下載 TW 原版](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Original.zip)，內含原生 Medium 和西文斜體。

![先依排版選普通版或 Vertical，再選 TW 或 TC，最後依裝置和字重選 X3、Original、Emboldened 或 CPFont](docs/choose-zh.png)

[普通版下載表](#standard) · [Vertical 預旋轉版下載表](#vertical) · [比較 TW 與 TC 字形](#forms)

**X3 找不到剛裝的字型？** 完整四樣式 TTF 可能超過韌體的記憶體映射限制，整個家族都不會列出。請先將同名舊資料夾移回電腦，再複製精簡版的家族資料夾並重新啟動。只覆蓋檔案可能會留下舊斜體。需要四種樣式且韌體支援 CPFont v4 時，可在普通版下載表選一個 CPFont 字重，例如 K10。請勿混裝同名 TTF 和 CPFont。

<a id="forms"></a>
## 比較字形

TW（月版）採用臺灣常見的現代寫法。TC（丹版）保留傳統鉛字印刷風格。兩種都是繁體字，試著比較下圖「青」的下半部與「者」的一點。

![TW 與 TC 的青、清、者、直、真、令、為、龍](docs/forms.png)

## 字重與樣式

![原版、K05、K10、K15 與 Medium 的中英文比較](docs/weights.png)

- **Original** 收錄 Regular、Medium、Bold 和各自的西文斜體，共六個 TTF。中文在斜體樣式中不會傾斜。
- **K05、K10、K15** 由原始 Regular 和 Italic 各自加粗，約略對應 KOReader 的 +½、+1、+1½。每組沿用原生 Bold 和 Bold Italic。加粗後字元稍寬，可能改變換行。
- **Medium** 直接使用兩套來源字型的原生 Medium。雖然 K10 和 Medium 的目標字重都是 500，字腔、筆畫與間距仍有差異。建議在平常使用的字級比較兩者。

<a id="standard"></a>
## 普通版下載

每個連結都是獨立的 ZIP。使用原生直排時請優先選普通版 TTF，直排標點和字形替換仍取決於閱讀軟體。

| 下載項目 | TW 月版 | TC 丹版 |
|---|---|---|
| TTF · 原版 | [ZIP · 54.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Original.zip) | [ZIP · 54.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Original.zip) |
| TTF · 加粗版 | [ZIP · 110.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Emboldened.zip) | [ZIP · 110.8 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Emboldened.zip) |
| TTF · X3 精簡版 | [ZIP · 73.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-X3.zip) | [ZIP · 73.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-X3.zip) |
| CPFont · 原版 | [ZIP · 138.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Original-CPFont.zip) | [ZIP · 138.1 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 140.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-Medium-CPFont.zip) | [ZIP · 140.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 141.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-K05-CPFont.zip) | [ZIP · 141.1 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 143.6 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-K10-CPFont.zip) | [ZIP · 143.4 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 144.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TW-K15-CPFont.zip) | [ZIP · 144.0 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TC-K15-CPFont.zip) |

<a id="vertical"></a>
## Vertical 預旋轉版

這組字型為 [KOReader Vertical Read 補丁](https://github.com/plateaukao/koreader_patch_vertical_read) 的排版方式製作。中文字形已先逆時針旋轉 90°，並換用直排標點。程式把橫排頁面順時針轉回 90° 後，中文正立，英文側排。若你看到整行中文字側倒，請切回普通版。

![TW 與 TC 預旋轉版在整頁轉向後的示意，包含引號、破折號及側排英文](docs/vertical.png)

上圖由實際 TTF 排字後旋轉，屬於軟體模擬。**KOReader 請下載 TTF。** 下表的 X3 和 CPFont 為實驗用，只有在閱讀器提供相同的整頁旋轉流程時才適用。單純切換螢幕方向或開啟原生直排，通常不需要這些版本。

| 下載項目 | TW 月版 | TC 丹版 |
|---|---|---|
| TTF · 原版 | [ZIP · 54.6 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-Original.zip) | [ZIP · 54.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-Original.zip) |
| TTF · 加粗版 | [ZIP · 110.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-Emboldened.zip) | [ZIP · 110.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-Emboldened.zip) |
| TTF · X3 精簡版 | [ZIP · 73.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-X3.zip) | [ZIP · 73.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-X3.zip) |
| CPFont · 原版 | [ZIP · 137.5 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-Original-CPFont.zip) | [ZIP · 137.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 139.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-Medium-CPFont.zip) | [ZIP · 139.0 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 139.9 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-K05-CPFont.zip) | [ZIP · 139.7 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 141.2 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-K10-CPFont.zip) | [ZIP · 141.0 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 142.6 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TWVertical-K15-CPFont.zip) | [ZIP · 142.3 MB](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/GenKiMinEBGaramond-TCVertical-K15-CPFont.zip) |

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

- **TTF**　解壓縮後安裝需要的字型，或依閱讀器的方式匯入。部分系統會把 Medium 列成獨立家族。原版有完整六種樣式，加粗包有三個家族各四種樣式。
- **X3 精簡版**　每包包含原版及三套加粗版，各保留 Regular 和 Bold，以減少載入所需的資源。請將選定的家族資料夾複製到記憶卡的 `/fonts/`。精簡版與完整版的字元集相同。
- **CPFont v4**　每包一種家族，10 到 18 pt 每級 1 pt，每個字級有四種樣式。Medium 包使用 Medium 和 Medium Italic 作為正文與斜體。請保留家族資料夾，例如 `/fonts/GenKiMinEBGaramondTW-K10/GenKiMinEBGaramondTW-K10_16.cpfont`。同名家族請擇一安裝 TTF 或 CPFont。重新啟動閱讀器後選取字型。
- **相容性**　Witch(hunt) Reader 的主機版能載入 X3 字型組合和 CPFont。TTF 光柵化器可能略過少數複雜字，例如原版與粗體的「龘」。CPFont 有這個字的點陣，但部分西文連字與 OpenType 功能會受限。CrossPoint Reader 僅核對 v4 格式。本版尚未在實機測試。
- **檔案驗證**　可用 [SHA256SUMS](https://github.com/sungyachang/GenKiMin-EBGaramond/releases/download/v1.0.0/SHA256SUMS) 核對檔案。GitHub 自動產生的 Source code 只含程式和文件，字型請從上表下載。

## 來源與授權

感謝 But Ko 的[源起明體 GenKiMin2 2.000](https://github.com/ButTaiwan/genyo-font)、[EB Garamond 1.003](https://github.com/octaviopardo/EBGaramond12) 的作者群與 [Witch(hunt) Reader](https://github.com/jpirnay/witchhunt-reader) 的轉換工具。加粗由 [font-embolden](https://github.com/sungyachang/font-embolden) 完成。合併與驗證工具由 OpenAI Codex 協助開發。

字型採用 [SIL Open Font License 1.1](OFL.txt)。分享時請保留授權及著作權聲明，遵守保留名稱規定，不得單獨販售字型。

[姊妹專案 GenKiMin Alegreya](https://github.com/sungyachang/GenKiMin-Alegreya) · [回報問題](https://github.com/sungyachang/GenKiMin-EBGaramond/issues)
