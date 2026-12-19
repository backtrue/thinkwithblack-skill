# Claude 安裝套件維護

`python3 scripts/build-free-edition.py package --output /absolute/output/directory` 額外產生 `ThinkWithBlack-Claude-版本.zip`。此 ZIP 以 `thinkwithblack-365/` 為唯一根目錄，根目錄包含安裝入口 `SKILL.md`，完整繁體中文教材及附件位於 `resources/`。原始教材逐檔保留，安裝入口將方法取用方式對應為讀取已安裝檔案

```sh
python3 scripts/build-claude-edition.py verify
python3 scripts/build-claude-edition.py package --output /absolute/output/directory
claude plugin validate . --strict
```

儲存庫的 `.claude-plugin/marketplace.json` 以明列的 Skill 路徑提供同一入口；Claude 免費帳號使用[官方自訂 Skill ZIP 上傳流程](https://support.claude.com/en/articles/12512180-use-skills-in-claude#add-and-use-custom-skills)，市集入口以帳號實際提供的功能為準。帳號安裝與觸發驗證保存介面回應，與本機格式檢查分開記錄

既有雙語與英文教材下載包沿用原內容。Claude ZIP 保留 365 份方法、7 項補充工具、可執行檢查附件、索引、範例、背景範本及授權，並記錄壓縮與解壓縮大小；打包檢查將解壓縮總量控制在 30 MB 以下。此大小檢查參考[官方 Skills API 文件](https://platform.claude.com/docs/en/build-with-claude/skills-guide#limits-and-constraints)，Claude 網頁版的實際上傳結果由帳號介面驗證
