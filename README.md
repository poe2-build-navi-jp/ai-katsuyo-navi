# AI活用ナビ

スマホで仕事・暮らしにAIを使う人のための、詰まり解決ガイドと無料道具のサイト（オカピ研究所）。

- 公開URL: https://ai-katsuyo-navi.pages.dev/
- Cloudflare Pagesプロジェクト: `ai-katsuyo-navi`（専用プロジェクト）
- 戦略: PoE2ビルドナビ型（詰まった症状キーワード→無料ガイド→note有料¥500入口→Museガイド¥980）。計画は `~/workspace/proactivity/ai-site-plan-20261219/strategy-exceed-poe2.md`

## 構成

- `build.py` — 静的サイト生成スクリプト（ページ内容はここに集約）
- `site/` — 生成物（デプロイ対象）

## ビルドとデプロイ

```bash
cd ~/workspace/ai-katsuyo-navi
python3 build.py
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf-wrangler.py pages deploy site --project-name ai-katsuyo-navi --branch main
```

## 運用メモ

- ガイド追加は週3本目安。Search Consoleで表示が出た近接キーワードを増産する。
- ハブ・料金表は月1回見直し、確認日を更新する。
- 導線計測はGA4イベント `note_cta_click`＋UTM（utm_source=ai-katsuyo-navi）。GA4プロパティ作成とタグ設置、Search Console登録は未実施（GSC: okapi.researchinstitute@gmail.com／GA4: alones_aqua@icloud.com の既存の使い分け）。
- 順位・PV・売上は保証しない。着手後30日でSearch Consoleの表示数を見て増産／停止を判断する。
