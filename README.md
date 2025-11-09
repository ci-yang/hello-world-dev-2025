# Hello World Dev Conference 2025 Slides

![楊驊（Jason Yang）演講宣傳照](assets/intro.png)

這裡是我在 [Hello World Dev Conference 2025](https://hwdc.ithome.com.tw/2025/session-page/4050) 所分享的投影片專案。主題為「不是用 AI，而是和 AI 一起工作：一場來自開發現場的 AI 流程導入」，聚焦如何把 AI 打造成與開發者協作的夥伴，而非額外負擔。

## Slide-Driven Development（SDD）流程
- **撰寫 Markdown**：所有內容以 `docs/pages/<slug>.md` 為準。維持 slug 風格命名（例如 `intro`, `closing`）。
- **AI 生成 HTML**：將 Markdown 交給 AI（或腳本）轉成對應的 `slides/<slug>.html` 片段，並在檔首保留 `<!-- Source: docs/pages/<slug>.md -->` 註記。
- **更新投影片清單**：調整 `docs/slides-manifest.json`，讓 `id` 保持 1 起算的連號，`html`/`markdown` 指向正確檔案，`title` 對應 Markdown 的第一個標題。
- **檢查輸出**：如有修改腳本，執行 `python3 -m py_compile scripts/*.py` 確認語法無誤，再透過瀏覽器開啟投影片驗證載入與導覽是否正常。

## 專案結構速覽
- `docs/pages/`：投影片原始 Markdown。
- `slides/`：自動 / 半自動產生的 HTML 片段。
- `docs/slides-manifest.json`：投影片順序與載入設定。
- `presentation.html`：投影片殼層，透過 manifest 動態載入片段。
- `scripts/`：包含 `create_slide.py` 等自動化工具，可協助批次建立或調整投影片。

## 本地啟動方式
1. 進入專案根目錄後啟動簡易伺服器：
   ```bash
   python3 -m http.server 8000
   ```
2. 在瀏覽器開啟投影片：
   - **Reveal.js 版本**（推薦）：`http://localhost:8000/reveal-presentation.html`
   - 原始版本：`http://localhost:8000/presentation.html`
3. 利用鍵盤方向鍵或 UI 控制項切換投影片；URL `#slide-<id>` 會對應 manifest 中的連號。

### Reveal.js 版本特色
- 使用業界標準的 [Reveal.js](https://revealjs.com/) 框架
- 內建進度條、幻燈片編號、鍵盤快捷鍵
- 支持觸控手勢導航
- 按 `k` 鍵進入/退出全屏模式
- 保留所有原始自定義樣式和設計
- 平滑的幻燈片過渡效果

## 自動化與協作建議
- 使用 `python3 scripts/create_slide.py <slug> --title "<Title>"` 可同時建立 Markdown、HTML 範本並更新 manifest。
- 若需要重建片段，可搭配 `scripts/extract_slides.py` 或自訂流程，但請先備份既有 HTML。
- 發 PR 前建議再次啟動投影片檢視動態載入是否正常，並確認 manifest JSON 格式正確。

歡迎在 Issue 或 PR 中提供回饋，讓這套 SDD 流程與演講內容持續演進。
