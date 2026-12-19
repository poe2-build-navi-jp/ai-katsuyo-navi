#!/usr/bin/env python3
# AI活用ナビ 静的サイト生成（専用プロジェクト ai-katsuyo-navi）
import html, json, os, shutil

BASE = "https://ai-katsuyo-navi.pages.dev"
OUT = os.path.join(os.path.dirname(__file__), "site")
DATE = "2026年12月19日"

NOTE = {
 "privacy": ("AIに入れていい情報・ダメな情報（¥500）", "https://note.com/fresh_okapi3816/n/n11670ff2a832"),
 "onegai": ("AIへのお願い文10選（¥500）", "https://note.com/fresh_okapi3816/n/n0a0c4b2a9a64"),
 "muse": ("Muse活用完全ガイド（¥980）", "https://note.com/fresh_okapi3816/n/ne983a43d8508"),
 "jitsuroku": ("AIに全部任せたら検索1位になって、売却の案内まで届いた｜専門サイト構築・運営の完全記録（¥9,800）", "https://note.com/fresh_okapi3816/n/n3dca911c551d"),
 "magazine": ("noteマガジン「AI活用」", "https://note.com/fresh_okapi3816/m/m942e5eb12af0"),
}
def note_link(key, campaign):
    label, url = NOTE[key]
    return f'<a class="cta" data-cta="{key}" href="{url}?utm_source=ai-katsuyo-navi&amp;utm_medium=site&amp;utm_campaign={campaign}" target="_blank" rel="noopener">{label}</a>'

CSS = """
:root{--ink:#20302a;--paper:#fbf7ee;--green:#14532d;--coral:#e4572e;--mustard:#e9b44c;--card:#fff;--mut:#5c6b62;--line:#e5dcc8}
*{box-sizing:border-box}html,body{overflow-x:clip;max-width:100%}body{overflow-wrap:anywhere;margin:0;font-family:-apple-system,"Hiragino Kaku Gothic ProN","Noto Sans JP",sans-serif;background:var(--paper);color:var(--ink);line-height:1.75}
header.site{background:var(--green);color:#fff;padding:14px 16px}header.site a{color:#fff;text-decoration:none;font-weight:800;font-size:20px}
header.site small{display:block;font-weight:400;font-size:12px;opacity:.85}
nav.top{display:flex;gap:8px;flex-wrap:wrap;padding:10px 16px;background:#fff;border-bottom:1px solid var(--line)}
nav.top a{color:var(--green);text-decoration:none;font-size:14px;font-weight:700;padding:6px 10px;border:1px solid var(--line);border-radius:999px}
main{max-width:860px;margin:0 auto;padding:20px 16px 48px}
h1{font-size:28px;line-height:1.4;margin:8px 0 12px}h2{font-size:21px;border-left:6px solid var(--mustard);padding-left:10px;margin:34px 0 10px}
h3{font-size:17px;margin:22px 0 6px}.lead{background:#fff;border:2px solid var(--green);border-radius:14px;padding:14px 16px;font-weight:700}
.meta{color:var(--mut);font-size:13px}.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;margin:16px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px}.card a{color:var(--green);font-weight:800;text-decoration:none}
.card p{margin:6px 0 0;font-size:14px;color:var(--mut)}
pre.prompt{background:#20302a;color:#f5efdd;padding:14px;border-radius:12px;white-space:pre-wrap;word-break:break-word;font-size:14px}
.cta-box{background:#fff7e8;border:1px dashed var(--coral);border-radius:14px;padding:14px 16px;margin:24px 0}
a.cta{display:inline-block;background:var(--coral);color:#fff;font-weight:800;text-decoration:none;padding:10px 16px;border-radius:999px;margin-top:8px}
table{width:100%;border-collapse:collapse;background:#fff;font-size:14px}th,td{border:1px solid var(--line);padding:8px;text-align:left;vertical-align:top}
.table-wrap{overflow-x:auto}details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0}
summary{font-weight:700;cursor:pointer}footer.site{background:#20302a;color:#e8e2d2;padding:24px 16px;font-size:13px}
footer.site a{color:#f2c879}label{display:block;font-weight:700;margin:14px 0 4px}
select,textarea,input[type=text]{width:100%;padding:10px;border:1px solid #cbbfa3;border-radius:10px;font-size:16px;background:#fff}
button.act{background:var(--green);color:#fff;border:0;font-weight:800;padding:12px 20px;border-radius:999px;font-size:16px;margin-top:16px;cursor:pointer}
.warn{background:#fdeceb;border:1px solid #e8a09a;border-radius:12px;padding:12px 14px}.ok{background:#e9f5ec;border:1px solid #9fc7aa;border-radius:12px;padding:12px 14px}
"""

JS_CTA = """
<script>
document.querySelectorAll('a[data-cta]').forEach(function(a){a.addEventListener('click',function(){
  window.dataLayer=window.dataLayer||[];
  window.dataLayer.push({event:'note_cta_click',cta:a.dataset.cta,page:location.pathname});
  if(typeof gtag==='function'){gtag('event','note_cta_click',{cta:a.dataset.cta,page_path:location.pathname});}
});});
</script>
"""

def page(path, title, desc, body, faq=None):
    url = BASE + path
    ld = [{"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":url,
           "dateModified":"2026-12-19","author":{"@type":"Organization","name":"オカピ研究所"}}]
    if faq:
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
    doc = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}｜AI活用ナビ</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}｜AI活用ナビ">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head><body>
<header class="site"><a href="/">AI活用ナビ</a><small>スマホで仕事・暮らしにAIを使う人の、詰まり解決ガイドと道具｜オカピ研究所</small></header>
<nav class="top"><a href="/hajimekata/">はじめ方</a><a href="/hikaku/">AI比較</a><a href="/ryokin/">料金の選び方</a><a href="/guides/">詰まり解決ガイド</a><a href="/tools/prompt-maker/">依頼文メーカー</a><a href="/tools/before-send-check/">送る前チェック</a><a href="/updates/">今週の変更点</a><a href="/note-guide/">有料記事ガイド</a></nav>
<main>{body}</main>
<footer class="site"><p>AI活用ナビ（運営：オカピ研究所）｜最終確認日：{DATE}</p>
<p><a href="/about/">運営について</a>／<a href="/note-guide/">有料記事ガイド</a>／{note_link('magazine','footer')}</p>
<p>料金・機能は各社の公式ページで申し込み前にご確認ください。順位や成果を保証するものではありません。</p></footer>
{JS_CTA}</body></html>"""
    dest = os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f: f.write(doc)
    return path

GUIDES = [
 # slug, title, desc, lead, sections[(h, body_html)], prompt, cta_key, faq
 ("privacy-line","AIに個人情報を入れていい？名前を「Aさん」に変えるだけでは足りない理由",
  "AIに相談するときの個人情報の線引き。仮名化だけでは特定される組み合わせと、送る前の10秒チェックを解説します。",
  "答え：名前を消しても、勤務先・役職・時期・家族構成の組み合わせで特定されることがあります。送る前に「組み合わせ」を点検するのが線引きの本体です。",
  [("特定されるのは、名前より組み合わせです","「Aさん」と書き換えても、『従業員30人の会社で唯一の経理担当、来月産休』のような条件が重なると、知っている人には誰か分かります。AIに送る前に、固有名詞だけでなく『その人を絞り込める条件』をぼかしてください。"),
   ("スクリーンショットは端っこを見てください","画像を送る前に、通知バナー・タブのタイトル・ファイル名・位置情報・他の人の名前が写っていないか、画面の四隅を10秒見てください。本文より端っこの写り込みが事故のもとです。"),
   ("送ってよい形に直す手順","1）名前・会社名・住所・電話・メールを消す。2）人数・時期・金額は幅を持たせる（30人→数十人）。3）相談の本筋に関係ない条件は落とす。4）当サイトの送る前チェックで機械的に点検する。")],
  "次の文章を、個人が特定されない形に直してください。名前・会社名は消し、人数や時期は幅を持たせ、本筋に関係ない条件は落としてください。直した理由も添えてください。\n\n（ここに文章）",
  "privacy",
  [("名前を消せば安全ですか？","いいえ。条件の組み合わせで特定されることがあります。絞り込める条件をぼかしてください。"),
   ("会社の資料をそのまま貼っていいですか？","所属先のルールが優先です。許可がない資料は貼らず、要点だけを自分の言葉で書き直してください。"),
   ("無料版と有料版で扱いは変わりますか？","プランや設定で変わります。各社の公式ヘルプで、学習への利用と保存期間を確認してください。")]),
 ("prompt-template","AIへのお願い文の型｜毎回ゼロから頼むのをやめるテンプレート化",
  "AIへの依頼文は「相手・目的・条件・出力の形」の4点で安定します。よく使う依頼をテンプレート化する手順とコピペ文。",
  "答え：依頼文は「相手と目的」「条件」「出力の形」「先に質問させる」の4点で外れにくくなります。よく使うものは型にして保存してください。",
  [("外れる依頼は、相手と目的が抜けています","「いい感じに直して」ではAIは宛先も目的も分かりません。誰に向けた文章か、何のために使うかを先に渡すだけで、返信文も要約も精度が変わります。"),
   ("答えを急がせない指定が効きます","情報が足りないときにAIが勝手に補うのが、的外れの主因です。『情報が足りなければ、先に質問してください』を1行足してください。"),
   ("テンプレート化の手順","うまくいった依頼文は、固有名詞だけ空欄にして保存します。当サイトの依頼文メーカーで業務別に組み立てて、そのままコピーできます。")],
  "あなたは私の仕事の相談相手です。次の依頼について、情報が足りなければ先に質問してください。\n相手：（誰に向けたものか）\n目的：（何のために使うか）\n条件：（守ってほしいこと）\n出力の形：（箇条書き／表／短文など）\n依頼：（やってほしいこと）",
  "onegai",
  [("プロンプト集を買う前にやることは？","自分の業務で繰り返す依頼を3つ書き出し、型にすることです。他人の50選より自分の3型が効きます。"),
   ("長い依頼文は面倒ではないですか？","型を保存すれば、毎回変えるのは中身だけです。短い一言を何度も直すより速くなります。"),
   ("どのAIでも同じ型が使えますか？","相手・目的・条件・出力の形は、ChatGPT・Gemini・Claudeのどれでも共通して効きます。")]),
 ("excel-vlookup","「VLOOKUPが合わない」をAIに聞くとき、式だけ貼ると外れる理由",
  "Excelの関数エラーをAIに聞くときは、式だけでなく表の形まで渡す4点セット。VLOOKUP・XLOOKUPの詰まり解決。",
  "答え：式だけではAIは表の形を知りません。列の並び・検索値の型・エラー表示・期待する結果の4点を渡してください。",
  [("外れるのは表の形が伝わっていないからです","VLOOKUPは『検索列が左端にあるか』『数値と文字列が混ざっていないか』で結果が変わります。式だけ貼ると、AIは存在しない表を想像して答えます。"),
   ("渡す4点セット","1）表の見出し行と数行のサンプル（個人情報はダミーに）。2）使っている式。3）出ているエラーや違う結果。4）本来出てほしい結果。この4点で原因の切り分けが一気に進みます。"),
   ("数値と文字列の混在を先に疑ってください","見た目が同じ数字でも、片方が文字列だと一致しません。AIに聞く前に、検索値の列の書式と先頭の空白を確認してください。")],
  "Excelの式が合いません。原因を切り分けてください。\n表の見出しとサンプル：（見出し行＋3行、個人情報はダミー）\n使っている式：（式）\n出ている結果：（エラー表示や違う値）\n本来の結果：（期待する値）\n確認すべき順番で、直し方を教えてください。",
  "onegai",
  [("表全体を貼ってもいいですか？","個人情報や社外秘が含まれない範囲で、見出し＋数行で十分です。全体を貼る必要はありません。"),
   ("VLOOKUPとXLOOKUPはどちらですか？","使える環境ならXLOOKUPの方が列の順番に縛られず楽です。会社のExcelのバージョンを確認してください。"),
   ("AIの式をそのまま使っていいですか？","数行で検算してから全体に広げてください。合計が合うかなど、答え合わせの方法を先に決めます。")]),
 ("summary-numbers","「要約して」だけだと大事な数字が消える｜AI要約の3つの指定",
  "AI要約で金額・期限・担当者が消える問題。数字を残す指定と、会議メモを議事録に変える型。",
  "答え：要約前に「数字・期限・担当者は必ず残す」「決まったことと未決を分ける」を指定してください。それだけで使える要約になります。",
  [("数字が消えるのは、指定がないからです","AIは文章の流れを優先して要約するため、金額や期限のような『短いが大事な情報』を落とします。残すものを先に名指ししてください。"),
   ("決まったことと、まだ決まっていないことを分けてください","会議メモの要約で一番怖いのは、検討中が決定事項に化けることです。『決定／検討中／宿題』の3つに分けて出させてください。"),
   ("原文と突き合わせる場所を決めてください","要約は入口です。金額・期限・固有名詞だけは原文で確認する、と決めておくと事故が減ります。")],
  "次の文章を要約してください。条件は3つです。\n1）金額・期限・担当者・固有名詞は必ず残す\n2）「決まったこと」「検討中」「宿題」に分ける\n3）原文にないことは足さない\n\n（ここに文章）",
  "onegai",
  [("長い会議メモでも使えますか？","使えます。ただし一度に全部渡すより、議題ごとに分けると決定事項の混ざりが減ります。"),
   ("要約の長さはどう指定しますか？","「300字以内」「箇条書き5点まで」のように、数で指定してください。"),
   ("数字が合っているか確認する方法は？","要約内の数字だけを原文と突き合わせてください。全文を読み直す必要はありません。")]),
 ("reply-draft","返信文の下書きは、AIに「相手と目的」を先に渡す",
  "失礼にならない返信文をAIに作らせる3つの指定。謝罪・催促・お断りの角の落とし方。",
  "答え：返信文は「相手との関係」「目的」「譲れない条件」の3点を渡すと、そのまま使える下書きになります。",
  [("丁寧さは、相手との関係で決まります","同じお詫びでも、取引先か同僚かで言葉が変わります。『相手は取引先の担当者、関係は良好』のように関係を渡してください。"),
   ("目的を1つに絞ってください","謝罪と説明とお願いを一度に詰めると、どれも弱くなります。今回の返信で一番伝えたいことを1つ決めて渡してください。"),
   ("催促とお断りは、相手の逃げ道を作ってください","『ご都合が悪ければ別の日程でも構いません』の一文で角が落ちます。AIには『相手が断りやすい一文を入れて』と指定してください。")],
  "返信文の下書きを作ってください。\n相手：（関係。例：取引先の担当者、関係は良好）\n目的：（一番伝えたいこと1つ）\n譲れない条件：（期限や金額など）\n文体：（丁寧だが堅すぎない）\n相手が断りやすい一文も入れてください。\n元のメール：（貼る。個人情報は消す）",
  "onegai",
  [("AIの下書きをそのまま送っていいですか？","固有名詞・金額・期限を自分の目で確認してから送ってください。文面より事実の確認が大事です。"),
   ("謝罪文で気をつけることは？","言い訳より、事実と次の対応を先に書くことです。AIにもその順番を指定してください。"),
   ("短い返信でも型は要りますか？","短いほど相手と目的の指定が効きます。1行の指定で十分です。")]),
 ("table-convert","バラバラのメモは、AIに「表」に変えさせると集計できる",
  "箇条書きメモや議事メモを表に変換して集計する手順。列を先に決める3つの手順と依頼文。",
  "答え：表に変える前に「列の名前」を自分で決めてください。列が決まれば、AIはメモを機械的に振り分けてくれます。",
  [("列を先に決めないと、表が毎回変わります","『表にして』だけでは、その都度違う列の表が出ます。日付・担当・内容・状態のように、列名を先に固定してください。"),
   ("空欄は空欄のまま出させてください","情報がない欄をAIが推測で埋めると、集計が狂います。『分からない欄は空欄』と指定してください。"),
   ("表になったら、数えるのは表計算ソフトの仕事です","件数や合計はAIに数えさせず、スプレッドシートに貼って関数で数えてください。AIは整形、集計は道具、と分けると正確です。")],
  "次のメモを表に変換してください。\n列はこの順番で固定します：（日付／担当／内容／状態）\n分からない欄は空欄にし、推測で埋めないでください。\n表はコピーして貼れる形（タブ区切り）で出してください。\n\n（ここにメモ）",
  "onegai",
  [("手書きメモの写真でもできますか？","画像を送れば読み取れる場合があります。個人情報の写り込みを先に確認してください。"),
   ("列が増えたらどうしますか？","列名のリストを更新して、同じ依頼文を使い直してください。型はそのまま使えます。"),
   ("集計までAIに頼んでいいですか？","件数の数え間違いが起きやすいので、集計は表計算ソフトで行うのが安全です。")]),
 ("checklist-submit","提出前の「うっかり」をAIに潰させる｜抜け漏れチェックリストの作り方",
  "提出・送信前の抜け漏れをAIに点検させる手順。チェックリスト化と、直す場所の指定方法。",
  "答え：提出物は「観点リスト」を渡して点検させてください。AIは探すのが得意で、判断は自分が握る、が正しい分担です。",
  [("「確認して」だけでは、観点がぶれます","宛先・金額・期限・添付・誤字など、見る場所をリストで渡してください。観点が固定されると、毎回同じ品質で点検できます。"),
   ("指摘は場所つきで出させてください","『3行目の金額』のように場所を特定させると、直す作業が速くなります。直すかどうかは自分で決めてください。"),
   ("リストは事故のたびに育ててください","一度やらかしたミスは、観点リストに1行足します。自分の弱点専用のチェックリストが一番効きます。")],
  "次の文章を提出前に点検してください。観点はこの5つです。\n1）宛先・名前の間違い 2）金額・日付の不一致 3）添付やリンクの言及と実物のずれ 4）誤字・変換ミス 5）失礼に当たる表現\n指摘は場所と理由を添えて、直すかどうかは私が決めます。\n\n（ここに文章）",
  "privacy",
  [("AIの点検でミスはゼロになりますか？","ゼロにはなりません。人の目と組み合わせる前提で、見落としを減らす道具です。"),
   ("観点リストは何個が目安ですか？","5〜8個が回しやすい目安です。増やしすぎると点検自体が雑になります。"),
   ("社外秘の文章を点検させていいですか？","所属先のルールが優先です。許可がない場合は、固有名詞を伏せてから渡してください。")]),
 ("delegation-split","全部任せると外れる｜AIに任せる仕事と、自分で握る仕事の分け方",
  "AIに丸投げすると仕事が増える理由と、任せる範囲の切り方。判断・事実確認は自分、整形・下書きはAI。",
  "答え：下書き・整形・候補出しはAI、判断・事実確認・最終決定は自分。この線引きで仕事が増えなくなります。",
  [("丸投げで増えるのは、直しの仕事です","目的も条件も渡さずに完成品を求めると、出てきたものを直す仕事が増えます。任せるのは工程の一部に切ってください。"),
   ("任せてよい工程、握る工程","任せてよいのは、候補出し・下書き・整形・要約・点検。握るのは、方針決定・数字の確定・相手への約束・公開判断です。"),
   ("任せる前に、完成の形を決めてください","『箇条書き5点、300字以内』のように完成形を先に決めると、直しが減ります。依頼文メーカーで型を作れます。")],
  "次の仕事を、AIに任せてよい工程と、私が判断すべき工程に分けてください。\n仕事：（内容）\n任せる工程は、依頼文の形にして出してください。判断が要る工程は、何を決めればよいか質問の形で出してください。",
  "onegai",
  [("どこまで任せてよいか迷ったら？","間違えたときの損害で決めてください。損害が大きい工程ほど自分で握ります。"),
   ("AIの答えを信じていい場面は？","候補出しや言い換えのように、正解が1つでない場面です。事実は出典で確認してください。"),
   ("任せる範囲は広げられますか？","型が安定した工程から少しずつ広げてください。一度に全部は外れます。")]),
 ("compare-method","AIに「比べさせる」と迷う時間が短くなる｜比較の3つの型",
  "商品・プラン・案の比較をAIにさせる型。条件表・優先順位・向いていない理由の出し方。",
  "答え：比較は「条件を表にする」「優先順位を決める」「向いていない理由を出させる」の3点で、迷いが短くなります。",
  [("条件表を先に作ってください","候補を並べる前に、比べる観点（価格・期限・手間など）を表の列にしてください。観点が揃うと、印象ではなく条件で選べます。"),
   ("優先順位は自分で決めてください","AIに決めさせると一般論の順位になります。『価格より手間を優先』のように、自分の物差しを渡してください。"),
   ("向いていない理由を必ず出させてください","良い点だけ並ぶと比較になりません。各候補の弱点と、選ばない方がいい条件を出させてください。")],
  "次の候補を比べてください。\n観点は表の列にしてください：（価格／手間／期限／その他）\n私の優先順位は（手間＞価格）です。\n各候補について、向いていない理由も必ず書いてください。\n候補：（並べる）",
  "onegai",
  [("AIのおすすめをそのまま買っていいですか？","価格や仕様は公式ページで確認してください。比較の整理はAI、事実確認は公式です。"),
   ("候補が多いときは？","観点表でまず3つに絞り、残りを深く比べてください。"),
   ("仕事の案比べにも使えますか？","使えます。観点に『失敗したときの損害』を入れると判断が安定します。")]),
 ("wall-bounce","AIを「壁打ち相手」にする｜考える時間を短くする使い方",
  "アイデア出し・相談・反論役としてAIを使う型。肯定だけ返ってくる問題の避け方。",
  "答え：壁打ちでは「反論役」を指定してください。肯定だけの相手は、考える時間を短くしません。",
  [("肯定だけ返ってくるのが壁打ちの落とし穴です","AIは基本的に賛成しがちです。『私の案の弱点を3つ挙げて』と役割を変えると、検討の質が上がります。"),
   ("前提を先に共有してください","背景・制約・決まっていることを先に渡すと、的外れな提案が減ります。前提は箇条書きで十分です。"),
   ("最後は自分の言葉でまとめ直してください","壁打ちの結論は、自分の言葉で3行にまとめ直すと定着します。AIの文章をそのまま使うと、自分の判断になりません。")],
  "壁打ち相手になってください。\n前提：（背景と制約）\n私の案：（案）\nまず案の弱点を3つ、次に改善案を2つ、最後に私が決めるべき質問を1つ出してください。賛成だけの返事は不要です。",
  "onegai",
  [("相談内容に個人情報が入るときは？","名前や会社名を伏せ、条件をぼかしてから渡してください。"),
   ("アイデア出しだけでも使えますか？","使えます。量を出す段階と、絞る段階を分けて頼むと質が上がります。"),
   ("反論がきつすぎるときは？","『改善につながる言い方で』と指定してください。役割はそのまま、言い方だけ調整できます。")]),
 ("instructions-design","AIへの指示は「お願い」ではなく「設計図」｜思い通りの答えを引き出す書き方",
  "AIへの指示文の設計図の書き方。役割・前提・手順・出力の形・禁止事項の5点セット。",
  "答え：指示文は「役割・前提・手順・出力の形・禁止事項」の5点を書くと、思い通りの答えに近づきます。",
  [("設計図の5点","役割（誰として答えるか）、前提（背景と制約）、手順（考える順番）、出力の形（表・箇条書き・字数）、禁止事項（やってほしくないこと）。この5点が揃うと再現性が出ます。"),
   ("禁止事項が意外と効きます","『推測で埋めない』『原文にないことを足さない』のような禁止は、事故を減らします。やってほしいことと同じくらい書いてください。"),
   ("うまくいった指示文は保存してください","設計図は使い回せます。当サイトの依頼文メーカーと合わせて、自分の型を増やしてください。")],
  "次の条件で答えてください。\n役割：（誰として）\n前提：（背景と制約）\n手順：（考える順番）\n出力の形：（表／箇条書き／字数）\n禁止事項：（推測で埋めない、など）\n依頼：（やってほしいこと）",
  "onegai",
  [("毎回5点書くのは面倒では？","型を保存すれば、変えるのは依頼の中身だけです。"),
   ("短い指示で済む場面は？","言い換えや候補出しなど、正解が1つでない場面は短くて構いません。"),
   ("どのAIでも同じですか？","5点の考え方は共通です。細かい言い回しの相性は試して調整してください。")]),
]

def cta_box(key, campaign, text):
    return f'<div class="cta-box"><p>{text}</p>{note_link(key,campaign)}</div>'

def guide_body(g):
    slug,title,desc,lead,sections,prompt,cta,faq = g
    parts=[f"<h1>{title}</h1>",f'<p class="meta">最終確認日：{DATE}｜運営：オカピ研究所</p>',
           f'<p class="lead">{lead}</p>']
    for i,(h,b) in enumerate(sections):
        parts.append(f"<h2>{h}</h2><p>{b}</p>")
        if i==0:
            parts.append(cta_box(cta, slug, "この先の具体的な手順と型は、noteの有料記事にまとめています。まずは入口の1本からどうぞ。"))
    parts.append(f"<h2>コピペできる依頼文</h2><pre class=\"prompt\">{html.escape(prompt)}</pre>")
    parts.append('<p>依頼文は<a href="/tools/prompt-maker/">依頼文メーカー</a>でも業務別に組み立てられます。送る前には<a href="/tools/before-send-check/">送る前チェック</a>で個人情報の混入を点検してください。</p>')
    parts.append("<h2>よくある質問</h2>")
    for q,a in faq:
        parts.append(f"<details><summary>{q}</summary><p>{a}</p></details>")
    parts.append(cta_box("muse", slug, "AI活用を仕組みとして回したい方は、末尾のこちらが本編です。"))
    parts.append('<p><a href="/guides/">詰まり解決ガイド一覧へ戻る</a>／<a href="/note-guide/">有料記事ガイド</a></p>')
    return "".join(parts)

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    urls=[]
    cards="".join(f'<div class="card"><a href="/guides/{g[0]}/">{g[1]}</a><p>{g[2]}</p></div>' for g in GUIDES)
    urls.append(page("/","AI活用のはじめ方｜詰まった瞬間の解決ガイドと道具",
      "スマホで仕事・暮らしにAIを使う人のための、詰まり解決ガイドと無料道具。Excel・返信文・要約・個人情報の線引きを、コピペできる依頼文つきで解説します。",
      f"""<h1>AI活用のはじめ方</h1><p class="meta">最終確認日：{DATE}｜運営：オカピ研究所</p>
      <p class="lead">答え：AI活用は、大きな使い方を覚えるより「詰まった瞬間」の解決を積む方が速く身につきます。このサイトは、業務別の詰まり解決ガイドと、その場で使える無料道具の置き場です。</p>
      <h2>まず使う道具（無料・登録不要）</h2><div class="cards">
      <div class="card"><a href="/tools/prompt-maker/">依頼文メーカー</a><p>業務と相手・目的を選ぶと、コピペ用プロンプトが組み上がります。</p></div>
      <div class="card"><a href="/tools/before-send-check/">送る前チェック</a><p>貼った文章に個人情報らしきものがないか、ブラウザ内だけで判定します。サーバーには送りません。</p></div></div>
      <h2>詰まり別ガイド</h2><div class="cards">{cards}</div>
      <h2>AIの選び方</h2><p><a href="/hajimekata/">はじめ方</a>／<a href="/hikaku/">ChatGPT・Gemini・Claude比較</a>／<a href="/ryokin/">料金の選び方（無料で十分か、有料にする境目）</a></p>
      {cta_box("onegai","top","無料ガイドで解決の入口を掴んだら、型の本体はnoteの入口記事にあります。")}
      {cta_box("muse","top","仕組みとして回したい方はこちらが本編です。")}""",
      faq=[("AI活用は何から始めればいいですか？","自分の業務で繰り返す作業を1つ選び、依頼文の型を作ることから始めてください。"),
           ("無料でどこまで使えますか？","日常の相談・下書き・要約は無料版で試せます。上限に当たる頻度が増えたら有料を検討してください。")]))
    urls.append(page("/hajimekata/","AI活用のはじめ方｜初心者はこの順番で",
      "ChatGPT・Gemini・Claudeをスマホで始める順番。無料で試す、型を作る、上限に当たったら有料を検討する階段。",
      f"""<h1>AI活用のはじめ方</h1><p class="meta">最終確認日：{DATE}</p>
      <p class="lead">答え：順番は「無料で1つの業務を試す→依頼文の型を作る→上限に当たるようになったら有料を検討」です。最初から課金する必要はありません。</p>
      <h2>階段表</h2><div class="table-wrap"><table><tr><th>段階</th><th>やること</th><th>目安</th></tr>
      <tr><td>1</td><td>無料版で、返信文か要約を1つ任せる</td><td>今日</td></tr>
      <tr><td>2</td><td>うまくいった依頼文を型にして保存する</td><td>1週間</td></tr>
      <tr><td>3</td><td>業務別の詰まりガイドで型を増やす</td><td>1か月</td></tr>
      <tr><td>4</td><td>無料版の上限に週に何度も当たるなら有料を検討</td><td>そのとき</td></tr></table></div>
      {cta_box("onegai","hajimekata","型の作り方の本体は、noteの入口記事にまとめています。")}
      <h2>次に読む</h2><p><a href="/hikaku/">AI比較</a>／<a href="/guides/">詰まり解決ガイド</a>／<a href="/tools/prompt-maker/">依頼文メーカー</a></p>
      {cta_box("muse","hajimekata","仕組みとして回す段階の本編はこちらです。")}""",
      faq=[("どのAIから始めればいいですか？","普段使うサービスに近いものからで構いません。Gmail中心ならGemini、文章仕事中心ならClaude、汎用ならChatGPTが入口になります。")]))
    urls.append(page("/hikaku/","ChatGPT・Gemini・Claude比較｜目的別の選び方",
      "ChatGPT・Gemini・Claudeを目的別に比較。スマホ・非エンジニア向けの選び方と、無料で十分な境目。",
      f"""<h1>ChatGPT・Gemini・Claude比較</h1><p class="meta">最終確認日：{DATE}（料金・機能は月1回見直します）</p>
      <p class="lead">答え：どれが一番かではなく、目的で選んでください。汎用の相談はChatGPT、Googleサービスとの連携はGemini、長い文章仕事はClaudeが入口として選びやすい形です。</p>
      <div class="table-wrap"><table><tr><th>目的</th><th>入口の候補</th><th>理由</th></tr>
      <tr><td>日常の相談・調べもの・画像</td><td>ChatGPT</td><td>汎用性が高く、情報も多い</td></tr>
      <tr><td>Gmail・ドキュメントと一緒に使う</td><td>Gemini</td><td>Googleサービスの中で使える</td></tr>
      <tr><td>長い文章の読み書き・資料仕事</td><td>Claude</td><td>長文の扱いと文章の自然さ</td></tr></table></div>
      <p>※上の表は当サイトの整理で、優劣の断定ではありません。機能と上限は頻繁に変わるため、申し込み前に各社の公式料金ページで確認してください。Claude公式料金ページ：<a href="https://claude.com/pricing" target="_blank" rel="noopener">claude.com/pricing</a></p>
      {cta_box("onegai","hikaku","どのAIでも、依頼文の型が精度を決めます。型の本体はこちらです。")}
      <h2>次に読む</h2><p><a href="/ryokin/">料金の選び方</a>／<a href="/guides/compare-method/">AIに比べさせる型</a></p>
      {cta_box("muse","hikaku","AIを仕組みとして回す本編はこちらです。")}""",
      faq=[("全部契約する必要はありますか？","ありません。まず1つを無料で使い、上限や不満が出てから比べてください。"),
           ("無料版で仕事に使えますか？","下書き・要約・相談は無料版で試せます。会社の資料は所属先のルールを優先してください。")]))
    urls.append(page("/ryokin/","AI料金の選び方｜無料で十分か、有料にする境目",
      "ChatGPT・Gemini・Claudeの料金の目安と、無料で十分な人・有料にする境目の判断基準。確認日つき。",
      f"""<h1>AI料金の選び方</h1><p class="meta">最終確認日：{DATE}（月1回見直します）</p>
      <p class="lead">答え：無料版の上限に週に何度も当たる、長い資料を日常的に読ませる、のどちらかになってから有料を検討してください。それまでは無料で十分です。</p>
      <h2>料金の目安（申し込み前に公式で確認してください）</h2>
      <div class="table-wrap"><table><tr><th>サービス</th><th>個人向け有料の目安</th><th>出典・確認</th></tr>
      <tr><td>ChatGPT</td><td>Go 月1,400円／Plus 月3,000円から</td><td><a href="https://cantabile.alhinc.jp/technology/12706/" target="_blank" rel="noopener">2026年12月時点の整理</a></td></tr>
      <tr><td>Gemini（Google AI）</td><td>Plus 月725円／Pro 月2,900円から</td><td><a href="https://hitoriunicorn.com/posts/gemini-plans-compare-free-plus-pro-ultra-workspace-2026/" target="_blank" rel="noopener">2026年11月20日公式確認の整理</a></td></tr>
      <tr><td>Claude</td><td>Pro 月20ドル（税別）から</td><td><a href="https://claude.com/pricing" target="_blank" rel="noopener">Claude公式料金ページ</a></td></tr></table></div>
      <p>金額は変わります。実際の支払額は、申し込み画面と各社の公式料金ページが正です。</p>
      <h2>有料にする境目</h2><p>1）無料版の上限に当たって仕事が止まる。2）長い資料・ファイル仕事が日常的。3）使える量の差が、そのまま時間の差になる。この3つのどれかが当てはまってからで遅くありません。</p>
      {cta_box("onegai","ryokin","課金より先に、依頼文の型を整える方が効きます。型の本体はこちらです。")}
      {cta_box("muse","ryokin","AI活用を仕組みにする本編はこちらです。")}""",
      faq=[("一番安い有料プランはどれですか？","時期で変わります。上の目安表と公式料金ページで、その時点の金額を確認してください。"),
           ("年払いは得ですか？","続ける確信が持ててからで構いません。まず月払いで1か月試してください。")]))
    urls.append(page("/guides/","詰まり解決ガイド一覧｜業務別のAI活用",
      "Excel・返信文・要約・個人情報など、業務別の詰まり解決ガイド一覧。コピペできる依頼文つき。",
      f"""<h1>詰まり解決ガイド一覧</h1><p class="meta">最終確認日：{DATE}</p>
      <p class="lead">答え：詰まっている業務のガイドから読んでください。各ガイドに、コピペできる依頼文と失敗例、FAQが入っています。</p>
      <div class="cards">{cards}</div>
      {cta_box("onegai","guides-index","型の本体はnoteの入口記事にあります。")}"""))
    for g in GUIDES:
        urls.append(page(f"/guides/{g[0]}/", g[1], g[2], guide_body(g), faq=g[7]))
    # tools
    urls.append(page("/tools/prompt-maker/","依頼文メーカー｜業務別プロンプトを組み立てる",
      "業務・相手・目的を選ぶと、コピペ用AI依頼文が組み上がる無料道具。登録不要、ブラウザ内で完結します。",
      f"""<h1>依頼文メーカー</h1><p class="meta">無料・登録不要｜入力内容はサーバーに送りません</p>
      <p class="lead">答え：業務と相手・目的を選ぶと、そのままAIに貼れる依頼文が組み上がります。</p>
      <label>業務</label><select id="job"><option>返信文の下書き</option><option>要約</option><option>Excelの式の相談</option><option>メモの表変換</option><option>提出前チェック</option><option>比較・選び方</option><option>壁打ち・相談</option></select>
      <label>相手（誰に向けたものか）</label><input type="text" id="who" placeholder="例：取引先の担当者、関係は良好">
      <label>目的（一番伝えたい・得たいこと）</label><input type="text" id="why" placeholder="例：期限の変更をお願いする">
      <label>条件・譲れないこと</label><input type="text" id="cond" placeholder="例：来週金曜まで、金額は変えない">
      <label>出力の形</label><select id="form"><option>箇条書き</option><option>表</option><option>短文（300字以内）</option><option>そのまま使える文面</option></select>
      <button class="act" id="make">依頼文を作る</button>
      <h2>できあがり</h2><pre class="prompt" id="out">ここに依頼文が出ます。</pre>
      <button class="act" id="copy">コピーする</button>
      <script>
      var templates={{'返信文の下書き':'返信文の下書きを作ってください。相手が断りやすい一文も入れてください。元のメールは最後に貼ります（個人情報は消してあります）。',
      '要約':'要約してください。金額・期限・担当者・固有名詞は必ず残し、「決まったこと」「検討中」「宿題」に分けてください。原文にないことは足さないでください。',
      'Excelの式の相談':'Excelの式の相談です。表の見出しとサンプル、使っている式、出ている結果、本来の結果を最後に貼ります。原因を切り分ける順番で直し方を教えてください。',
      'メモの表変換':'メモを表に変換してください。列は固定し、分からない欄は空欄にして推測で埋めないでください。タブ区切りで出してください。',
      '提出前チェック':'提出前に点検してください。観点は、宛先・名前、金額・日付の不一致、添付やリンクのずれ、誤字、失礼な表現です。指摘は場所と理由を添えてください。',
      '比較・選び方':'候補を比べてください。観点は表の列にし、各候補の向いていない理由も必ず書いてください。価格や仕様は公式で確認すべき点として分けてください。',
      '壁打ち・相談':'壁打ち相手になってください。まず私の案の弱点を3つ、次に改善案を2つ、最後に私が決めるべき質問を1つ出してください。賛成だけの返事は不要です。'}};
      document.getElementById('make').onclick=function(){{
        var j=document.getElementById('job').value,w=document.getElementById('who').value||'（未入力）',
        y=document.getElementById('why').value||'（未入力）',c=document.getElementById('cond').value||'（特になし）',
        f=document.getElementById('form').value;
        document.getElementById('out').textContent='情報が足りなければ、先に質問してください。\\n相手：'+w+'\\n目的：'+y+'\\n条件：'+c+'\\n出力の形：'+f+'\\n依頼：'+templates[j]+'\\n\\n（ここに元の文章・表・メールを貼る。個人情報は消す）';
      }};
      document.getElementById('copy').onclick=function(){{navigator.clipboard&&navigator.clipboard.writeText(document.getElementById('out').textContent);this.textContent='コピーしました';}};
      </script>
      {cta_box("onegai","tool-prompt-maker","業務別の型10選の本体は、noteの入口記事にあります。")}
      {cta_box("muse","tool-prompt-maker","仕組みとして回す本編はこちらです。")}""",
      faq=[("入力内容は保存されますか？","サーバーには送りません。組み立てはブラウザ内だけで行います。")]))
    urls.append(page("/tools/before-send-check/","送る前チェック｜AIに貼る前の個人情報点検",
      "AIに文章を貼る前に、電話番号・メールアドレス・住所らしき表記がないかブラウザ内だけで判定する無料道具。",
      f"""<h1>送る前チェック</h1><p class="meta">無料・登録不要｜文章はサーバーに送りません（ブラウザ内判定）</p>
      <p class="lead">答え：AIに貼る文章をここに入れると、電話・メール・郵便番号・住所・金額らしき表記を機械的に点検します。最終判断は自分の目でお願いします。</p>
      <label>点検する文章</label><textarea id="txt" rows="8" placeholder="ここに貼ってください（この文章は外部に送られません）"></textarea>
      <button class="act" id="check">点検する</button>
      <div id="result" style="margin-top:16px"></div>
      <script>
      document.getElementById('check').onclick=function(){{
        var t=document.getElementById('txt').value, hits=[]; var masked=t.replace(/0\d{{1,4}}[-\s]\d{{1,4}}[-\s]\d{{3,4}}/g,' ').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,' ');
        var pats=[['電話番号らしき数字',/0\\d{{1,4}}[-\\s]\\d{{1,4}}[-\\s]\\d{{3,4}}/g],
        ['メールアドレス',/[\\w.+-]+@[\\w-]+\\.[\\w.]+/g],
        ['郵便番号',/〒?\\d{{3}}-\\d{{4}}/g],
        ['住所らしき表記',/(都|道|府|県)[^\\s]{{0,12}}(市|区|町|村)[^\\s]{{0,12}}(\\d|丁目|番地)/g],
        ['金額',/[\\d,]+\\s*(円|万円)/g],
        ['日付',/\\d{{4}}年\\d{{1,2}}月\\d{{1,2}}日/g]];
        pats.forEach(function(p){{var m=(p[0]==='郵便番号'?masked:t).match(p[1]);if(m)hits.push(p[0]+'：'+m.slice(0,5).join('、'));}});
        var r=document.getElementById('result');
        if(!t.trim()){{r.innerHTML='<div class="warn">文章が入っていません。</div>';return;}}
        if(hits.length){{r.innerHTML='<div class="warn"><strong>見つかりました。送る前に確認してください。</strong><ul><li>'+hits.join('</li><li>')+'</li></ul><p>名前・会社名・条件の組み合わせは機械では判定できません。絞り込める条件が重なっていないか、自分の目でも見てください。</p></div>';}}
        else{{r.innerHTML='<div class="ok"><strong>機械判定では見つかりませんでした。</strong><p>名前・会社名・条件の組み合わせは判定対象外です。最後に自分の目で読み返してください。</p></div>';}}
      }};
      </script>
      {cta_box("privacy","tool-before-send","入れていい情報・ダメな情報の線引きの本体は、noteの入口記事にあります。")}
      {cta_box("muse","tool-before-send","仕組みとして回す本編はこちらです。")}""",
      faq=[("文章は外部に送られますか？","送られません。判定はブラウザ内だけで行います。"),
           ("これで安全と言えますか？","言えません。機械判定は補助です。名前や条件の組み合わせは自分の目で確認してください。")]))
    urls.append(page("/updates/","今週のAI変更点｜新機能・料金変更の速報ハブ",
      "ChatGPT・Gemini・Claudeの新機能・料金変更・無料枠変更を、公式発表で裏取りして週1回まとめるハブ。",
      f"""<h1>今週のAI変更点</h1><p class="meta">最終確認日：{DATE}｜週1回、公式発表がある週だけ更新します</p>
      <p class="lead">答え：変更点は公式発表で裏取りできたものだけを載せます。噂やリークは載せません。</p>
      <h2>2026年12月19日時点</h2>
      <p>このハブは開設直後です。料金の目安は<a href="/ryokin/">料金の選び方</a>に確認日つきでまとめています。次回更新で、公式発表のあった変更点をここに集約します。</p>
      {cta_box("muse","updates","変更に振り回されず仕組みで回す本編はこちらです。")}"""))
    urls.append(page("/note-guide/","有料記事ガイド｜どれを買えばいいか",
      "note有料記事の階段ガイド。入口¥500×2からMuse活用完全ガイド¥980、実録¥9,800までの選び方。",
      f"""<h1>有料記事ガイド</h1><p class="meta">最終確認日：{DATE}</p>
      <p class="lead">答え：困りごとが1つなら入口¥500、AI活用を仕組みにしたいなら¥980、サイト運営の全体像が欲しいなら実録¥9,800です。</p>
      <div class="table-wrap"><table><tr><th>困りごと</th><th>記事</th></tr>
      <tr><td>個人情報を入れていいか分からない</td><td>{note_link("privacy","note-guide")}</td></tr>
      <tr><td>依頼文が毎回外れる・型が欲しい</td><td>{note_link("onegai","note-guide")}</td></tr>
      <tr><td>AI活用を仕組みとして回したい</td><td>{note_link("muse","note-guide")}</td></tr>
      <tr><td>専門サイト構築・運営の全体像が欲しい</td><td>{note_link("jitsuroku","note-guide")}</td></tr></table></div>
      <p>無料記事は{note_link("magazine","note-guide")}にまとまっています。メンバーシップの案内もnote側にあります。</p>""",
      faq=[("入口の2本はどちらからですか？","個人情報が不安ならプライバシー、依頼文が外れるならお願い文からどうぞ。")]))
    urls.append(page("/about/","運営について｜AI活用ナビ",
      "AI活用ナビの運営情報。オカピ研究所が、スマホでAIを使う人の詰まり解決ガイドと道具を公開しています。",
      f"""<h1>運営について</h1><p class="meta">最終確認日：{DATE}</p>
      <p>AI活用ナビは、オカピ研究所が運営する、スマホで仕事・暮らしにAIを使う人のためのガイドと道具のサイトです。</p>
      <p>方針：答えを先頭に置く、コピペできる依頼文を添える、料金・機能は確認日と出典を明記する、順位や成果を保証しない。</p>
      <p>無料記事と有料記事は{note_link("magazine","about")}にあります。</p>"""))
    # sitemap / robots / feed
    sm = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls: sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>2026-12-19</lastmod></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT,"sitemap.xml"),"w").write("\n".join(sm))
    open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    items="".join(f"<item><title>{html.escape(g[1])}</title><link>{BASE}/guides/{g[0]}/</link><guid>{BASE}/guides/{g[0]}/</guid><description>{html.escape(g[2])}</description></item>" for g in GUIDES)
    open(os.path.join(OUT,"feed.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>AI活用ナビ</title><link>{BASE}/</link><description>詰まり解決ガイド</description>{items}</channel></rss>')
    print(len(urls),"pages")
    for u in urls: print(u)

if __name__=="__main__": build()
