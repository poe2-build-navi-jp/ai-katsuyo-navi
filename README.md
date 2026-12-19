# AI活用ナビ

AIで稼ごう・副業しようとしている人のためのサイト（オカピ研究所）。2026-12-19に「生成AIの使い方」全般からAI副業向けへ寄せ直し、トップタイトルを「AI副業の始め方【初心者・スマホ】生成AIの使い方とnoteで稼ぐ手順」に変更、ハブ /fukugyo/（AI副業ロードマップ）を新設。実績バンド（フォロワー48人・PV42,936・売上8,820円・購入13件）は維持し、PoEであること・1本あたり価格・販売内訳は伏せる。

- 公開URL: https://ai-katsuyo-navi.pages.dev/
- Cloudflare Pagesプロジェクト: `ai-katsuyo-navi`（専用プロジェクト）
- 戦略: PoE2ビルドナビ型（詰まった症状キーワード→無料ガイド→note有料¥500入口→Museガイド¥980）。計画は `~/workspace/proactivity/ai-site-plan-20261219/strategy-exceed-poe2.md`

## 構成

- `build.py` — 静的サイト生成スクリプト。追加ガイドは `extra_part*.py`／`next10_part*.py`／`long_part*.py／fukugyo_part*.py` に分割
- `site/` — 生成物（デプロイ対象、2026-12-19時点で120ページ）

## ビルドとデプロイ

```bash
cd ~/workspace/ai-katsuyo-navi
python3 build.py
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf-wrangler.py pages deploy site --project-name ai-katsuyo-navi --branch main
```

## 運用メモ

- ガイド追加は週3本目安。Search Consoleで表示が出た近接キーワードを増産する。
- ハブ・料金表は月1回見直し、確認日を更新する。
- 導線計測はGA4イベント `note_cta_click`＋UTM（utm_source=ai-katsuyo-navi）。GA4プロパティ 570991787／測定ID `G-5WHCL02Z3Y` のタグを全120ページに設置済み（2026-12-19、build.py の `GA_TAG`、GA4: alones_aqua@icloud.com）。Search Consoleは soykururu143@gmail.com で登録しサイトマップ送信済み（2026-12-19。送信直後は「取得できませんでした」で、公開中の sitemap.xml 120件と robots.txt の Sitemap 行は正常なためGoogle側の処理待ち）。
- 順位・PV・売上は保証しない。着手後30日でSearch Consoleの表示数を見て増産／停止を判断する。
- note相互リンク（2026-12-19最適化）：サイト→noteは全120ページ、リンク先40件（無料記事35件＋有料4件＋マガジン）。ガイド↔note無料記事の対応は build.py の `NOTE_FREE`。note→サイトはマガジン86本中0本だったため、追加指示書を `~/workspace/ai-katsuyo-navi-link-audit-20261219/browser-instructions.md` に用意済み（優先度1：対応無料35本、2：残り無料42本、3：有料9本は無料部分末尾のみ）。
