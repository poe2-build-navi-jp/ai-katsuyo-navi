#!/usr/bin/env python3
# AI活用ナビ 静的サイト生成（専用プロジェクト ai-katsuyo-navi）
import html, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extra_part1 import EXTRA_1
from extra_part2 import EXTRA_2
from extra_part3 import EXTRA_3
from extra_part4 import EXTRA_4
from next10_part1 import NEW_GUIDES as NEW10_1
from next10_part2 import NEW_GUIDES as NEW10_2
from next10_part3 import NEW_GUIDES as NEW10_3
from long_part1 import NEW_GUIDES as LONG_1
from long_part2 import NEW_GUIDES as LONG_2
from long_part3 import NEW_GUIDES as LONG_3
from fukugyo_part1 import NEW_GUIDES as FUKUGYO_1
from fukugyo_part2 import NEW_GUIDES as FUKUGYO_2
from fukugyo_part3 import NEW_GUIDES as FUKUGYO_3
from fukugyo_part4 import NEW_GUIDES as FUKUGYO_4
from fukugyo2_part1 import NEW_GUIDES as FUKUGYO2_1
from fukugyo2_part2 import NEW_GUIDES as FUKUGYO2_2
from fukugyo2_part3 import NEW_GUIDES as FUKUGYO2_3
from fukugyo2_part4 import NEW_GUIDES as FUKUGYO2_4
from kw_part1 import NEW_GUIDES as KW_1
from kw_part2 import NEW_GUIDES as KW_2
from kw_part3 import NEW_GUIDES as KW_3
from kw2_part1 import NEW_GUIDES as KW2_1
from kw2_part2 import NEW_GUIDES as KW2_2
from kw2_part3 import NEW_GUIDES as KW2_3
EXTRA = {}
for _d in (EXTRA_1, EXTRA_2, EXTRA_3, EXTRA_4): EXTRA.update(_d)

BASE = "https://ai-katsuyo-navi.pages.dev"
OUT = os.path.join(os.path.dirname(__file__), "site")
DATE = "2026年12月19日"
GA_MEASUREMENT_ID = "G-5WHCL02Z3Y"  # GA4プロパティ 570991787
GA_TAG = f"""<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_MEASUREMENT_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA_MEASUREMENT_ID}');
</script>"""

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

# ガイド ↔ note無料記事の対応（相互リンク。note側は指示書で逆向きリンクを追加する）
NOTE_FREE = {
 "privacy-line": [("n0067b78884d5","家族の相談をAIにするとき、名前を「Aさん」に変えるだけでは足りません"),("nbeebf9ca59a1","AIに渡していい情報、ダメな情報｜チャットに入力する前の線引き"),("n39cbc01f7174","そのスクショ、端っこに名前が写ってます。AIに画像を送る前の10秒チェック")],
 "prompt-template": [("nb6cc2bfd3555","毎回ゼロから頼むのをやめる。AIへの「よく使う依頼」をテンプレート化する手順")],
 "excel-vlookup": [("ncbe95db589e5","「VLOOKUPが合わない」をAIに聞くとき、式だけ貼ると外れます")],
 "summary-numbers": [("n43d6b948eecd","「要約して」だけだと大事な数字が消える"),("nc679c0edfe83","長い資料はAIに読ませてから読む")],
 "reply-draft": [("na47773ee4c15","返信文の下書きは、AIに「相手と目的」を先に渡す")],
 "table-convert": [("n7a3b03ac72b9","バラバラのメモは、AIに「表」に変えさせると集計できる")],
 "checklist-submit": [("nca3e155f9294","提出前の「うっかり」をAIに潰させる。抜け漏れチェックリストの作り方")],
 "delegation-split": [("na2a2403ae8ec","全部任せると外れる。AIに任せる仕事と、自分で握る仕事の分け方"),("n52576cdd9bda","AIに丸投げすると仕事は増える。「任せる型」の4つの手順")],
 "compare-method": [("n27a0dfcaf080","AIに「比べさせる」と、迷う時間が短くなる。比較の3つの型")],
 "wall-bounce": [("n7e775d73e171","AIを「壁打ち相手」にする。考える時間を短くする3つの使い方")],
 "instructions-design": [("n7cf8240588ae","AIへの指示は「お願い」ではなく「設計図」"),("n3ca394fac0d6","AIへの頼み方で答えは劇的に変わる｜前提・役割・形式の3点セット")],
 "smartphone-ai-start": [("n2b3862ae87f7","AI活用はスマホだけでいい｜音声入力とスクリーンショットで頼み事の9割が終わる"),("n8ab4c468cf64","Museのアプリの始め方｜iPhoneでの初期設定")],
 "smartphone-only": [("n2b3862ae87f7","AI活用はスマホだけでいい｜音声入力とスクリーンショットで頼み事の9割が終わる")],
 "ai-sidejob-start": [("nadd63073f39b","AI副業、何から始める？未経験の最初の30日"),("n8ead040d040c","AI副業のジャンル選びで迷ったら")],
 "note-urenai": [("nd941bd1bcc62","有料記事を置いても1部も売れなかった時期に、測って分かった3つの穴"),("n9a6564ac2fd4","無料記事の最後にリンクを置いても売れない。置く場所は「詰まった瞬間」でした")],
 "gijiroku": [("n745c208c018b","会議メモはAIに渡せば議事録になる")],
 "ask-quality": [("n0061a597ce59","答えを急がせない。AIに先に質問させると、的外れな回答が減ります")],
 "privacy-company": [("nbeebf9ca59a1","AIに渡していい情報、ダメな情報｜チャットに入力する前の線引き")],
 "confidential-line": [("nbeebf9ca59a1","AIに渡していい情報、ダメな情報｜チャットに入力する前の線引き")],
 "learning-off": [("nbeebf9ca59a1","AIに渡していい情報、ダメな情報｜チャットに入力する前の線引き")],
 "sidejob-smartphone-jobs": [("nf58310d814f5","スマホだけでAI副業を始めるなら、できる仕事とできない仕事の線引き")],
 "sidejob-first-job": [("nb7adf1d09447","AI副業で応募しても通らないとき、直すのはプロフィールより『見本3本』でした")],
 "proposal-template": [("nd822a50b36e2","最初の1件が取れる提案文は、自己紹介から始まっていませんでした")],
 "note-follower": [("n6990f6719744","フォロワー48人でも有料記事は売れました"),("nc636c33d239c","note副業はフォロワーが少なくても売れました。検索から送る導線の作り方")],
 "note-free-part": [("n854ef5a4d22b","無料部分で全部説明すると売れません。有料ラインの切り方と、渡す順番"),("nf2bbfb0c5a4d","値下げしても売れなかった理由。価格より先に決める「階段」の話")],
 "chatgpt-uso": [("n52139db80b37","AIの「もっともらしい嘘」を見抜く裏取りの手順"),("ne9a8eb5899c6","AIの答えが間違っていた時の確かめ方")],
 "pdf-ai-summary": [("nc679c0edfe83","長い資料はAIに読ませてから読む")],
 "claude-howto": [("n6f2e44f44cb2","Muse AIの活用法まとめ"),("n0bdd582570f1","ChatGPTからMuseに乗り換えた理由")],
 "chatgpt-start-free": [("n8ab4c468cf64","Museのアプリの始め方｜iPhoneでの初期設定")],
 "ai-what-can-do": [("n2b3862ae87f7","AI活用はスマホだけでいい")],
 "work-examples": [("n52576cdd9bda","AIに丸投げすると仕事は増える。「任せる型」の4つの手順")],
 "office-efficiency": [("n52576cdd9bda","AIに丸投げすると仕事は増える。「任せる型」の4つの手順")],
 "chatgpt-work-first": [("n52576cdd9bda","AIに丸投げすると仕事は増える。「任せる型」の4つの手順")],
 "prompt-copy-work": [("nb6cc2bfd3555","毎回ゼロから頼むのをやめる。AIへの「よく使う依頼」をテンプレート化する手順")],
}
def free_note_link(key, title, campaign):
    return (f'<a data-cta="note-free" href="https://note.com/fresh_okapi3816/n/{key}'
            f'?utm_source=ai-katsuyo-navi&amp;utm_medium=site&amp;utm_campaign={campaign}&amp;utm_content=note-free" '
            f'target="_blank" rel="noopener">{html.escape(title)}（note・無料）</a>')
def note_free_section(slug):
    items = NOTE_FREE.get(slug)
    if items:
        lis = "".join(f"<li>{free_note_link(k,t,slug)}</li>" for k,t in items)
        return (f'<h2>noteの無料記事でも読めます</h2><p>同じ詰まりを、noteの無料記事でも扱っています。'
                f'フォローしておくと、新しい型が出たときに受け取れます。</p><ul>{lis}</ul>')
    return (f'<h2>noteの無料記事でも読めます</h2><p>このテーマの続きや実例は、'
            f'{note_link("magazine", slug)}の無料記事にまとまっています。フォローしておくと、新しい型が出たときに受け取れます。</p>')

CSS = """
:root{--ink:#191817;--paper:#f4efe6;--surface:#fffdf8;--accent:#0d5c4d;--accent2:#c8502e;--gold:#c9a227;--mut:#6f6a60;--line:#ddd3c0;--soft:#ece5d8;--radius:24px}
*{box-sizing:border-box}html{scroll-behavior:smooth}html,body{overflow-x:clip;max-width:100%}
body{margin:0;overflow-wrap:anywhere;font-family:-apple-system,BlinkMacSystemFont,"Hiragino Kaku Gothic ProN","Noto Sans JP",sans-serif;color:var(--ink);line-height:1.85;font-size:16px;-webkit-font-smoothing:antialiased;background:radial-gradient(circle at 88% -5%,rgb(201 162 39/.18),transparent 34rem),radial-gradient(circle at -10% 22%,rgb(13 92 77/.12),transparent 30rem),linear-gradient(180deg,#f8f3e9,var(--paper) 420px,#f7f2e9)}
body::before{content:"";position:fixed;inset:0;pointer-events:none;opacity:.35;background-image:radial-gradient(rgb(25 24 23/.10) .7px,transparent .8px);background-size:22px 22px;mask-image:linear-gradient(180deg,black,transparent 520px)}
::selection{background:#f0d48a}
a{color:var(--accent);text-underline-offset:3px}
header.site{position:sticky;top:12px;z-index:30;display:flex;align-items:center;gap:14px;margin:12px max(14px,calc((100% - 1120px)/2)) 0;padding:12px 18px;background:rgb(255 253 248/.82);backdrop-filter:blur(18px) saturate(1.4);border:1px solid rgb(221 211 192/.9);border-radius:999px;box-shadow:0 16px 44px rgb(60 48 28/.10)}
header.site a{color:var(--ink);text-decoration:none;font-weight:900;font-size:19px;letter-spacing:.04em;display:flex;align-items:center;gap:11px}
header.site a::before{content:"AI";display:grid;place-items:center;width:38px;height:38px;border-radius:12px;background:var(--ink);color:#f4efe6;font-size:13px;letter-spacing:.08em;transform:rotate(-4deg);box-shadow:4px 4px 0 var(--gold)}
header.site small{margin-inline-start:auto;color:var(--mut);font-size:11px;font-weight:700;letter-spacing:.14em;text-align:right;line-height:1.5}
nav.top{max-width:1120px;margin:14px auto 0;display:flex;gap:6px;flex-wrap:wrap;padding:0 20px;position:relative;z-index:2}
nav.top a{color:#4c4840;text-decoration:none;font-size:13px;font-weight:750;padding:7px 13px;border:1px solid var(--line);border-radius:999px;background:rgb(255 253 248/.65);transition:.2s}
nav.top a:hover{background:var(--ink);border-color:var(--ink);color:#fff;transform:translateY(-1px)}
main{width:100%;max-width:1120px;margin:0 auto;padding:34px 20px 84px;position:relative}
main::before{content:"AI SIDE JOB GUIDE";position:absolute;top:8px;right:18px;font-size:11px;font-weight:900;letter-spacing:.34em;color:var(--accent2);writing-mode:vertical-rl;opacity:.85}
main>*{max-width:780px;position:relative}main>.cards,main>.table-wrap{max-width:none}
h1{font-family:"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif;font-size:clamp(2.15rem,1.35rem + 3.6vw,3.7rem);line-height:1.22;letter-spacing:.005em;font-weight:800;margin:26px 0 18px;text-wrap:balance;max-width:12.5em}
h1::after{content:"";display:block;width:72px;height:6px;margin-top:24px;border-radius:99px;background:linear-gradient(90deg,var(--accent2) 0 38%,var(--gold) 38% 68%,var(--accent) 68%)}
h2{font-family:"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif;font-size:clamp(1.35rem,1.1rem + .9vw,1.75rem);line-height:1.45;margin:60px 0 16px;padding-top:30px;border-top:1px solid var(--ink);letter-spacing:.01em;position:relative}
h2::before{content:"◆";position:absolute;top:-11px;left:0;background:var(--paper);padding-right:12px;color:var(--accent2);font-size:13px}
h3{font-size:17px;margin:28px 0 6px}
p{margin:0 0 16px}
.lead{font-size:clamp(1.04rem,.99rem + .4vw,1.22rem);line-height:1.95;color:#f7f1e3;background:linear-gradient(135deg,#123f36,#0d5c4d 58%,#174f43);border-radius:28px;padding:28px 30px;margin:26px 0 10px;box-shadow:0 26px 54px rgb(13 60 50/.24);position:relative;overflow:hidden}
.lead::after{content:"";position:absolute;right:-44px;bottom:-64px;width:180px;height:180px;border:1px solid rgb(247 241 227/.28);border-radius:50%;box-shadow:0 0 0 28px rgb(247 241 227/.05),0 0 0 58px rgb(247 241 227/.04)}
.meta{display:inline-flex;color:var(--accent);background:#e7ddc8;border:1px solid var(--line);border-radius:999px;padding:4px 12px;font-size:12px;font-weight:800;letter-spacing:.08em}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(310px,100%),1fr));gap:18px;margin:22px 0;counter-reset:card}
.card{counter-increment:card;background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:24px;min-height:168px;display:flex;flex-direction:column;transition:transform .25s,box-shadow .25s,border-color .25s;position:relative;overflow:hidden}
.card::before{content:counter(card,decimal-leading-zero);color:var(--accent2);font-family:Georgia,serif;font-size:28px;font-style:italic;line-height:1;margin-bottom:16px}
.card::after{content:"→";position:absolute;right:20px;bottom:18px;width:34px;height:34px;display:grid;place-items:center;border:1px solid var(--line);border-radius:50%;color:var(--accent);transition:.25s}
.card:hover{transform:translateY(-5px) rotate(-.2deg);box-shadow:0 24px 48px rgb(60 48 28/.13);border-color:#c8b995}
.card:hover::after{background:var(--ink);color:#fff;border-color:var(--ink)}
.card a{color:var(--ink);font-size:17px;font-weight:850;text-decoration:none;line-height:1.55;display:block;padding-right:28px}
.card a:hover{color:var(--accent)}
.card p{margin:8px 0 0;font-size:14px;color:var(--mut);line-height:1.75;padding-right:34px}
pre.prompt{background:#171816;color:#f0eadb;padding:24px;border-radius:20px;white-space:pre-wrap;word-break:break-word;font-size:14px;line-height:1.85;box-shadow:0 22px 44px rgb(25 24 23/.18);border-top:8px solid var(--gold)}
.cta-box{background:var(--ink);color:#f4efe6;border-radius:28px;padding:28px;margin:34px 0;box-shadow:0 24px 50px rgb(25 24 23/.20);background-image:radial-gradient(circle at 92% 0,rgb(201 162 39/.35),transparent 16rem)}
.cta-box p{margin:0;font-size:17px;font-weight:700}
a.cta{display:inline-flex;align-items:center;gap:8px;background:#f0d48a;color:var(--ink);font-weight:900;text-decoration:none;padding:13px 21px;border-radius:999px;margin-top:18px;transition:.2s}
a.cta:hover{background:#fff;transform:translateY(-2px)}
a.cta::after{content:"→"}
footer.site a.cta{background:transparent;color:#f0d48a;padding:0;margin:0}
footer.site a.cta::after{content:""}
.table-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:20px;background:#fffdf8;margin:22px 0;box-shadow:0 16px 38px rgb(60 48 28/.07)}
table{width:100%;border-collapse:collapse;background:#fffdf8;font-size:14.5px;min-width:520px}
th,td{padding:15px 17px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
th{background:var(--ink);color:#f4efe6;font-size:13px;letter-spacing:.05em}
tr:last-child td{border-bottom:0}
details{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:4px 20px;margin:11px 0}
summary{font-weight:800;cursor:pointer;padding:14px 0;list-style:none}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";float:right;color:var(--accent2);font-size:20px;line-height:1}
details[open ] summary::after{content:"−"}
details p{padding-bottom:15px;color:#45413a}
footer.site{background:#141311;color:#cfc9bb;padding:54px max(20px,calc((100% - 1120px)/2));font-size:13.5px;line-height:1.9}
footer.site::before{content:"AI活用ナビ";display:block;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-size:34px;font-weight:800;color:#f4efe6;margin-bottom:18px}
footer.site a{color:#fff}
label{display:block;font-weight:800;margin:22px 0 7px;font-size:14px}
select,textarea,input[type=text]{width:100%;padding:14px 16px;border:1px solid #d8cdb6;border-radius:16px;font-size:16px;background:#fffdf8;color:var(--ink);box-shadow:inset 0 1px 0 #fff}
select:focus,textarea:focus,input:focus{outline:2px solid var(--accent);outline-offset:2px;border-color:transparent}
button.act{background:var(--accent2);color:#fff;border:0;font-weight:900;padding:15px 28px;border-radius:999px;font-size:15px;margin-top:22px;cursor:pointer;transition:.2s;box-shadow:0 12px 26px rgb(200 80 46/.26)}
button.act:hover{background:var(--ink);transform:translateY(-2px)}
.toc{background:var(--surface);border:1px solid var(--line);border-radius:20px;padding:20px 24px;margin:26px 0}.toc strong{font-size:13px;letter-spacing:.14em;color:var(--accent2)}.toc ol{margin:10px 0 0;padding-left:22px}.toc li{margin:5px 0}.toc a{color:var(--ink);text-decoration:none;font-weight:700;font-size:14.5px}.toc a:hover{color:var(--accent)}
.warn{background:#fdf0ec;border:1px solid #efc4b8;border-radius:16px;padding:17px 19px}
.ok{background:#eaf4ef;border:1px solid #b9d8c6;border-radius:16px;padding:17px 19px}
@media (max-width:640px){header.site{top:8px;margin-inline:10px;padding:10px 14px}header.site small{display:none}main{padding:24px 18px 72px}main::before{display:none}.lead{padding:23px 22px;border-radius:24px}.card{padding:20px;min-height:150px}nav.top{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding-inline:16px}nav.top a{white-space:nowrap}nav.top::-webkit-scrollbar{display:none}h1{max-width:none;font-size:2.05rem;line-height:1.3}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}

/* TCD-inspired refinement: airy, editorial, thin rules */
body{background:linear-gradient(180deg,#fbf8f1,#f4efe6 520px,#f8f4ec)}
header.site{box-shadow:0 10px 34px rgb(60 48 28/.07)}
main{padding-top:48px}
h1{letter-spacing:.02em}
.lead{box-shadow:0 30px 60px rgb(13 60 50/.20)}
.hero-visual{display:grid;grid-template-columns:1.25fr .75fr;gap:16px;max-width:none;margin:34px 0 8px}
.hero-visual div{border-radius:28px;min-height:220px;padding:26px;display:flex;flex-direction:column;justify-content:flex-end;overflow:hidden;position:relative}
.hero-visual .hv-main{background:radial-gradient(circle at 82% 18%,rgb(240 212 138/.9),transparent 9rem),linear-gradient(140deg,#1d1c1a,#0d5c4d 72%);color:#f7f1e3}
.hero-visual .hv-main::before{content:"";position:absolute;inset:auto -30px -70px auto;width:220px;height:220px;border:1px solid rgb(247 241 227/.35);border-radius:50%;box-shadow:0 0 0 34px rgb(247 241 227/.06),0 0 0 70px rgb(247 241 227/.04)}
.hero-visual .hv-side{background:linear-gradient(160deg,#e9dfca,#d8c9a8);color:#2a2721}
.hero-visual small{font-size:11px;font-weight:900;letter-spacing:.28em;text-transform:uppercase;opacity:.75}
.hero-visual strong{font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-size:clamp(1.5rem,1.2rem + 1.4vw,2.3rem);line-height:1.35;margin-top:10px;position:relative}
.hero-visual span{font-size:13.5px;opacity:.85;margin-top:8px;position:relative}
.card{border-top:6px solid #d8c9a8}
.card:nth-child(3n+2){border-top-color:var(--accent)}
.card:nth-child(3n){border-top-color:var(--accent2)}
@media (max-width:640px){main{padding-top:28px}.hero-visual{grid-template-columns:1fr}.hero-visual div{min-height:180px}.hero-visual .hv-side{min-height:140px}}

@supports (animation-timeline:view()){@media (prefers-reduced-motion:no-preference){.card,.cta-box,details{animation:rise .7s both;animation-timeline:view();animation-range:entry 0% entry 35%}@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}}}

/* 実績バンド */
.proof{max-width:none;background:var(--surface);border:1px solid var(--line);border-top:6px solid var(--gold);border-radius:28px;padding:28px;margin:30px 0;box-shadow:0 24px 50px rgb(60 48 28/.10)}
.proof .proof-kicker{font-size:11px;font-weight:900;letter-spacing:.28em;color:var(--accent2);text-transform:uppercase}
.proof h2{border:0;padding:0;margin:8px 0 6px}
.proof h2::before{content:""}
.proof .proof-lead{color:#45413a;margin:0 0 20px}
.proof-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.proof-stat{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:18px 16px}
.proof-stat b{display:block;font-family:Georgia,"Hiragino Mincho ProN",serif;font-size:clamp(1.5rem,1.1rem + 1.6vw,2.2rem);line-height:1.15;color:var(--accent)}
.proof-stat span{display:block;font-size:12.5px;font-weight:800;color:var(--mut);margin-top:6px;line-height:1.6}
.proof-flex{display:grid;grid-template-columns:1fr 340px;gap:24px;align-items:start;margin-top:22px}
.proof-flex img{width:100%;height:auto;border-radius:18px;border:1px solid var(--line);display:block}
/* 読者心理：直感で分かる入口（2026-12-19） */
h1 .h1-sub{display:block;font-family:-apple-system,BlinkMacSystemFont,"Hiragino Kaku Gothic ProN","Noto Sans JP",sans-serif;font-size:clamp(1rem,.95rem + .5vw,1.25rem);font-weight:800;line-height:1.6;color:var(--accent);letter-spacing:.01em;margin-top:14px;max-width:26em}
.lead .lead-answer{display:block;font-weight:900;font-size:1.12em;line-height:1.75;margin-bottom:8px}
.now-choice{max-width:none;margin:26px 0 6px}
.now-choice>p{font-size:13px;font-weight:900;letter-spacing:.14em;color:var(--accent2);margin:0 0 12px}
.now-choice .cards{margin:0}
.card a .card-sub{display:block;font-size:13.5px;font-weight:800;color:var(--accent);margin-top:7px;line-height:1.6}
.card.choice{min-height:132px}
.card.choice a{font-size:19px}
.proof figcaption{font-size:12px;color:var(--mut);margin-top:8px;line-height:1.7}
.proof ul{margin:0;padding-left:20px}.proof li{margin:8px 0}
.cta-proof{display:block;margin-top:14px;font-size:13px;font-weight:700;color:#d8cfba;line-height:1.8}
.value-note{display:block;font-size:13.5px;color:var(--mut);margin-top:6px;line-height:1.75}
@media (max-width:640px){.proof{padding:22px 18px}.proof-grid{grid-template-columns:1fr 1fr}.proof-flex{grid-template-columns:1fr}}

/* パンくずリスト */
.breadcrumb{max-width:none;font-size:12.5px;line-height:1.6;color:var(--mut);margin:0 0 6px}
.breadcrumb ol{display:flex;flex-wrap:wrap;align-items:center;gap:2px 8px;list-style:none;margin:0;padding:0}
.breadcrumb li{display:inline-flex;align-items:center;gap:8px;min-width:0}
.breadcrumb li+li::before{content:"›";color:#b3a888;font-weight:900}
.breadcrumb a{color:var(--mut);text-decoration:none;font-weight:700;white-space:nowrap}
.breadcrumb a:hover{color:var(--accent);text-decoration:underline}
.breadcrumb [aria-current="page"]{color:var(--ink);font-weight:800}
.breadcrumb + h1{margin-top:14px}

/* メインメニュー（目的別グループ） */
nav.top{display:block}
.menu-toggle{display:none}
.menu-panel{display:flex;flex-wrap:wrap;align-items:center;gap:8px 20px;background:rgb(255 253 248/.78);border:1px solid var(--line);border-radius:20px;padding:10px 16px;box-shadow:0 10px 30px rgb(60 48 28/.06)}
.menu-group{display:inline-flex;align-items:center;flex-wrap:wrap;gap:5px}
.menu-group>span{font-size:10.5px;font-weight:900;letter-spacing:.14em;color:var(--accent2);margin-right:2px;white-space:nowrap}
.menu-group a{white-space:nowrap}
.menu-group a.active{background:var(--ink);border-color:var(--ink);color:#fff}
.menu-group a.active-section{border-color:var(--accent);color:var(--accent);box-shadow:inset 0 0 0 1px var(--accent)}
.menu-group a.menu-cta{background:#f0d48a;border-color:#e2c877;color:var(--ink);font-weight:900}
.menu-group a.menu-cta:hover{background:var(--ink);color:#fff}
.menu-group a.menu-cta.active{background:var(--ink);color:#f0d48a}

/* フッターメニュー */
.footer-nav{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:20px;margin:26px 0 8px;padding-top:24px;border-top:1px solid rgb(244 239 230/.18)}
.footer-nav h3{margin:0 0 8px;font-size:11px;letter-spacing:.16em;color:#f0d48a}
.footer-nav ul{list-style:none;margin:0;padding:0}
.footer-nav li{margin:4px 0}
.footer-nav a{text-decoration:none}
.footer-nav a:hover{text-decoration:underline}

@media (max-width:640px){
.breadcrumb ol{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}
.breadcrumb ol::-webkit-scrollbar{display:none}
.breadcrumb li{white-space:nowrap}
.breadcrumb [aria-current="page"]{max-width:58vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
nav.top{overflow:visible}
.menu-toggle{display:flex;align-items:center;justify-content:space-between;width:100%;padding:12px 18px;background:rgb(255 253 248/.9);border:1px solid var(--line);border-radius:999px;color:var(--ink);font-size:14px;font-weight:900;letter-spacing:.08em;cursor:pointer;box-shadow:0 10px 30px rgb(60 48 28/.07)}
.menu-toggle .bars{display:inline-flex;flex-direction:column;gap:4px}
.menu-toggle .bars i{display:block;width:20px;height:2px;background:var(--ink);border-radius:2px;transition:.2s}
.menu-toggle[aria-expanded="true"] .bars i:nth-child(1){transform:translateY(6px) rotate(45deg)}
.menu-toggle[aria-expanded="true"] .bars i:nth-child(2){opacity:0}
.menu-toggle[aria-expanded="true"] .bars i:nth-child(3){transform:translateY(-6px) rotate(-45deg)}
.menu-panel{display:none;margin-top:8px;padding:14px 16px;border-radius:20px}
.menu-panel.open{display:block}
.menu-group{display:block;padding:8px 0}
.menu-group+.menu-group{border-top:1px dashed var(--line)}
.menu-group>span{display:block;margin:0 0 7px}
.menu-group a{display:inline-flex;margin:0 4px 6px 0;padding:8px 13px}
}
"""

JS_CTA = """
<script>
(function(){var b=document.querySelector('.menu-toggle'),p=document.getElementById('menu-panel');
if(b&&p){b.addEventListener('click',function(){var open=p.classList.toggle('open');
b.setAttribute('aria-expanded',open?'true':'false');});}})();
document.querySelectorAll('a[data-cta]').forEach(function(a){a.addEventListener('click',function(){
  window.dataLayer=window.dataLayer||[];
  window.dataLayer.push({event:'note_cta_click',cta:a.dataset.cta,page:location.pathname});
  if(typeof gtag==='function'){gtag('event','note_cta_click',{cta:a.dataset.cta,page_path:location.pathname});}
});});
</script>
"""

# メインメニュー（目的別グループ。副業の導線を先頭に置く）
MENU_GROUPS = [
 ("始める", [("/fukugyo/", "AI副業ロードマップ"), ("/hajimekata/", "はじめ方")]),
 ("稼ぐ・売る", [("/guides/", "詰まり解決ガイド"), ("/note-guide/", "有料記事ガイド")]),
 ("比べる・選ぶ", [("/hikaku/", "AI比較"), ("/ryokin/", "料金の選び方")]),
 ("無料道具", [("/tools/", "道具一覧"), ("/tools/prompt-maker/", "依頼文メーカー"), ("/tools/before-send-check/", "送る前チェック")]),
 ("サイト案内", [("/updates/", "今週の変更点"), ("/about/", "運営について")]),
]

def menu_html(path):
    groups = []
    for label, links in MENU_GROUPS:
        anchors = []
        for href, text in links:
            cls = []
            if href == "/note-guide/":
                cls.append("menu-cta")
            aria = ""
            if path == href:
                cls.append("active")
                aria = ' aria-current="page"'
            elif href in ("/guides/", "/tools/") and path.startswith(href):
                cls.append("active-section")
            class_attr = f' class="{" ".join(cls)}"' if cls else ""
            anchors.append(f'<a href="{href}"{class_attr}{aria}>{text}</a>')
        groups.append(f'<div class="menu-group"><span>{label}</span>{"".join(anchors)}</div>')
    return ('<nav class="top" aria-label="メインメニュー">'
            '<button type="button" class="menu-toggle" aria-expanded="false" aria-controls="menu-panel">'
            '<span>メニュー</span><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span></button>'
            f'<div class="menu-panel" id="menu-panel">{"".join(groups)}</div></nav>')

def footer_nav_html():
    groups = []
    for label, links in MENU_GROUPS:
        items = "".join(f'<li><a href="{href}">{text}</a></li>' for href, text in links)
        groups.append(f'<div><h3>{label}</h3><ul>{items}</ul></div>')
    return f'<nav class="footer-nav" aria-label="フッターメニュー">{"".join(groups)}</nav>'

# パンくずリスト（表示＋BreadcrumbList構造化データ）
PAGE_LABELS = {
 "/fukugyo/": "AI副業ロードマップ",
 "/hajimekata/": "はじめ方",
 "/hikaku/": "AI比較",
 "/ryokin/": "料金の選び方",
 "/guides/": "詰まり解決ガイド",
 "/tools/": "無料道具",
 "/tools/prompt-maker/": "依頼文メーカー",
 "/tools/before-send-check/": "送る前チェック",
 "/updates/": "今週の変更点",
 "/note-guide/": "有料記事ガイド",
 "/about/": "運営について",
}

def breadcrumb_items(path, title):
    home = ("ホーム", "/")
    if path == "/":
        return [home]
    if path.startswith("/guides/") and path != "/guides/":
        short = title.split("｜")[0].strip()
        return [home, ("詰まり解決ガイド", "/guides/"), (short, path)]
    if path.startswith("/tools/") and path != "/tools/":
        return [home, ("無料道具", "/tools/"), (PAGE_LABELS.get(path, title), path)]
    if path == "/hajimekata/":
        return [home, ("AI副業ロードマップ", "/fukugyo/"), ("はじめ方", path)]
    return [home, (PAGE_LABELS.get(path, title.split("｜")[0].strip()), path)]

def breadcrumb_html(items):
    lis = []
    for i, (name, href) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li><span aria-current="page">{html.escape(name)}</span></li>')
        else:
            lis.append(f'<li><a href="{href}">{html.escape(name)}</a></li>')
    return f'<nav class="breadcrumb" aria-label="パンくずリスト"><ol>{"".join(lis)}</ol></nav>'

def breadcrumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": name,
                                 "item": BASE + href} for i, (name, href) in enumerate(items)]}

def split_title(title):
    if "｜" in title:
        a,b = title.split("｜",1)
        return a.strip(), b.strip()
    return title.strip(), ""
def h1_html(title, sub=""):
    main, auto = split_title(title)
    sub = sub or auto
    return f"<h1>{html.escape(main)}" + (f'<span class="h1-sub">{html.escape(sub)}</span>' if sub else "") + "</h1>"
def lead_html(lead):
    text = lead[3:] if lead.startswith("答え：") else lead
    # 最初の一文だけを大きく：読者はまず結論1文で「読む価値」を判断する
    idx = text.find("。")
    if 0 < idx < 90:
        return f'<p class="lead"><span class="lead-answer">{html.escape(text[:idx+1])}</span>{html.escape(text[idx+1:])}</p>'
    return f'<p class="lead">{html.escape(text)}</p>'
def card_html(slug, title, desc=""):
    main, sub = split_title(title)
    first = desc.split("。")[0] + "。" if desc else ""
    sub_html = f'<span class="card-sub">{html.escape(sub)}</span>' if sub else ""
    desc_html = f"<p>{html.escape(first)}</p>" if first else ""
    return f'<div class="card"><a href="/guides/{slug}/">{html.escape(main)}{sub_html}</a>{desc_html}</div>'
def now_choice(items):
    cards = "".join(f'<div class="card choice"><a href="{href}">{html.escape(label)}<span class="card-sub">{html.escape(sub)}</span></a></div>' for label,sub,href in items)
    return f'<section class="now-choice" aria-label="今の状態から選ぶ"><p>今の自分に近いものから、1つだけ選んでください</p><div class="cards">{cards}</div></section>'

# 見出し画像（OG画像）：文字は詰まりの一言だけ。情報量を詰め込まない
OG_PALETTES = [((13,92,77),(247,241,227),(201,162,39)),((25,24,23),(247,241,227),(200,80,46)),
               ((244,239,230),(25,24,23),(13,92,77)),((200,80,46),(255,253,248),(240,212,138))]
def make_og(slug, title):
    from PIL import Image, ImageDraw, ImageFont
    main, sub = split_title(title)
    # 長い主文は読者の言葉の核だけ残す（括弧内・後半の説明を落とす）
    hook = main.split("（")[0].strip()
    bg, fg, accent = OG_PALETTES[sum(slug.encode()) % len(OG_PALETTES)]
    img = Image.new("RGB",(1200,630),bg); d = ImageDraw.Draw(img)
    font_path = os.path.expanduser("~/.local/share/fonts/ZenMaruGothic-900.ttf")
    sub_font = ImageFont.truetype(font_path, 40)
    small_font = ImageFont.truetype(font_path, 34)
    # 折り返し：1行最大11文字目安、最大3行
    lines=[]; cur=""
    for ch in hook:
        cur+=ch
        if len(cur)>=11 and ch not in "、。・ー":
            lines.append(cur); cur=""
    if cur: lines.append(cur)
    lines=lines[:3]
    size = 92 if max(len(x) for x in lines)<=9 else 78
    font = ImageFont.truetype(font_path, size)
    d.rectangle([0,0,26,630], fill=accent)
    d.ellipse([930,-170,1330,230], outline=accent, width=3)
    d.ellipse([990,-110,1270,170], outline=accent, width=2)
    y = 300 - (len(lines)*int(size*1.28))//2
    for line in lines:
        d.text((84,y), line, font=font, fill=fg); y += int(size*1.28)
    if sub:
        d.rectangle([88,y+18,88+72,y+26], fill=accent)
        d.text((84,y+44), sub[:26], font=sub_font, fill=fg)
    d.text((84,548), "AI活用ナビ｜オカピ研究所", font=small_font, fill=accent)
    out_dir = os.path.join(OUT,"og"); os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, slug+".jpg"), quality=88)
    return f"/og/{slug}.jpg"

def page(path, title, desc, body, faq=None, og_slug=None):
    url = BASE + path
    ld = [{"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":url,
           "dateModified":"2026-12-19","author":{"@type":"Organization","name":"オカピ研究所",
           "sameAs":["https://note.com/fresh_okapi3816","https://note.com/fresh_okapi3816/m/m942e5eb12af0"]}},
          breadcrumb_ld(breadcrumb_items(path, title))]
    if faq:
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
    doc = f"""<!DOCTYPE html>
<html lang="ja"><head>{GA_TAG}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<meta name="theme-color" content="#f4efe6">
<title>{html.escape(title)}｜AI活用ナビ</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}｜AI活用ナビ">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{make_og(og_slug or (path.strip(chr(47)).replace(chr(47),chr(45)) or chr(116)+chr(111)+chr(112)), title)}"><meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head><body>
<header class="site"><a href="/">AI活用ナビ</a><small>AIで稼ぐ・副業を始める人のガイド<br>オカピ研究所</small></header>
{menu_html(path)}
<main>{breadcrumb_html(breadcrumb_items(path, title))}{body}</main>
<footer class="site"><p>AI活用ナビ（運営：オカピ研究所）｜最終確認日：{DATE}</p>
{footer_nav_html()}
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
("smartphone-ai-start","スマホでAIを使う方法（初心者）ChatGPT・Gemini・Claudeの始め方",
"スマホだけで生成AIを始める手順。公式アプリの入れ方、無料で試す最初の仕事、個人情報を入れないための準備。",
"答え：スマホでは公式アプリか公式サイトから無料で始められます。最初は返信文か要約を1つ任せ、うまくいった依頼文を保存してください。",
[("公式アプリか公式サイトから始めてください","検索結果や広告の似た名前のアプリではなく、各社の公式サイトからストアへ進んでください。開発元名と公式サイトの案内が一致するか確認すると、偽アプリを避けやすくなります。"),
("最初の仕事は、答え合わせできるものにしてください","返信文の下書き、短い文章の要約、言い換えのように、自分で良し悪しを判断できる仕事から始めてください。調べものは出典を開いて確認する前提にします。"),
("送る前の準備を先に決めてください","名前・会社名・住所などの個人情報は入れず、条件の組み合わせもぼかしてください。個人情報保護委員会も、生成AIへ個人情報を入力する際のリスクと利用規約の確認を注意喚起しています（出典：<a href=\"https://www.ppc.go.jp/files/pdf/230602_alert_generative_AI_service.pdf\" target=\"_blank\" rel=\"noopener\">個人情報保護委員会「生成AIサービスの利用に関する注意喚起等」</a>）。")],
"スマホでAIを使い始めたばかりです。次の返信文の下書きを作ってください。\n相手：（関係）\n目的：（一番伝えたいこと）\n条件：（譲れないこと）\n文体：丁寧だが堅すぎない\n元の文：（個人情報を消して貼る）",
"onegai",
[("パソコンがなくても使えますか？","使えます。相談・下書き・要約はスマホで十分です。長い資料仕事が増えたらパソコンも併用してください。"),
("無料で始められますか？","無料版から始められます。上限に当たる頻度が増えてから有料を検討してください。"),
("どのアプリを入れればいいですか？","公式サイトから案内されているアプリを入れてください。開発元名を確認してください。")]),
("ai-sidejob-start","AI副業の始め方（初心者・スマホ）最初の1件までの順番",
"AI副業をスマホで始める順番。分野選び、見本3本、提案文、稼げない原因の潰し方。収益保証なしの実務手順。",
"答え：AI副業は、分野を1つ決め、見本を3本作り、提案文で相手の困りごとに寄せる順番です。道具への課金は、稼げてからで構いません。",
[("稼げない原因は、AIの出力をそのまま納品することです","応募が通らない、納品で直しが増える原因の多くは、見本がないことと、出力の確認を省くことです。まず無料版で見本を作り、事実と数字は自分で確認してください。"),
("最初の30日は順番を固定してください","1週目に分野と道具を決め、2週目に見本3本、3週目にプロフィールと提案文、4週目に応募と改善です。順番を決めると、情報収集だけで終わらなくなります。"),
("スマホでできる仕事と、できない仕事を分けてください","文章の下書き・要約・提案文づくりはスマホで進められます。大量の表仕事や細かいデザイン確認はパソコンが向きます。できる範囲で最初の1件を取りにいってください。収益や受注を保証するものではありません。")],
"AI副業の見本を作ります。次の条件で、提案文の下書きを作ってください。\n分野：（ライティングなど）\n相手の困りごと：（募集文から読み取れること）\n私の見本：（3本の内容）\n条件：自己紹介から始めず、相手の困りごとへの答えから始める",
"onegai",
[("スマホだけで始められますか？","文章系の仕事は始められます。作業量が増えたらパソコン併用を検討してください。"),
("最初に課金すべきですか？","まず無料版で見本を作ってください。稼げてから課金する順番が安全です。"),
("どれくらい稼げますか？","保証はできません。見本と提案文の質、応募数で大きく変わります。")]),
("note-urenai","note有料記事が売れない理由｜導線・価格・無料部分の直し方",
"note有料記事が売れないときの直し方。無料記事の詰まった節への導線、価格の階段、有料ラインの切り方。",
"答え：売れない原因は価格より先に、導線の置き場所と無料部分の渡し方です。リンクは無料記事の最後ではなく、読者が詰まった節の直後に置いてください。",
[("置くことと、届けることは別です","有料記事を置いただけでは、必要な人に届きません。無料記事の中で読者が困る節の直後に、解決策として有料記事へのリンクを置いてください。"),
("無料部分で全部説明すると売れません","無料部分では判断材料を渡し、手順の本体と数字の表は有料範囲に置いてください。読者が『この先に答えがある』と分かる切り方にします。"),
("価格は階段で決めてください","入口は買いやすい価格、本編は手順の本体、上位は全部入り、という階段にすると値下げに頼らずに済みます。当サイトの実測では、フォロワー48人・直近1ヶ月売上8,820円・購入11月4件／12月9件でした。同じ結果を保証するものではありません。")],
"note有料記事の無料部分を点検してください。\n観点：1）読者の詰まりが冒頭で言語化されているか 2）無料で渡す範囲と有料範囲の境目が分かるか 3）価格の納得感があるか\n指摘は場所と理由を添えてください。\n無料部分：（貼る）",
"onegai",
[("値下げすれば売れますか？","買う理由が増えなければ売れません。先に導線と無料部分を直してください。"),
("フォロワーが少なくても売れますか？","検索から詰まった読者が来れば売れます。フォロワー数より導線です。"),
("有料ラインはどこで切りますか？","判断材料を渡した直後、手順の本体の手前です。")]),
("gijiroku","生成AIで議事録を作る方法｜決定事項と宿題を分けるプロンプト",
"会議メモから議事録をAIで作る手順。決定事項・検討中・宿題の分け方、数字と担当者を残す指定。",
"答え：議事録は「決定事項・検討中・宿題」の3つに分け、金額・期限・担当者を必ず残す指定で作ってください。検討中が決定に化ける事故を防げます。",
[("会議メモは、そのまま渡さないでください","個人名や社外秘が含まれる場合は、所属先のルールを優先し、伏せてから渡してください。議題ごとに分けると混ざりが減ります。"),
("3つに分ける指定が本体です","決まったこと、まだ検討中のこと、誰がいつまでにやる宿題。この3分類で出させると、会議後の確認が速くなります。"),
("数字と固有名詞だけ原文で確認してください","金額・期限・担当者は要約で落とされやすい部分です。議事録内の数字だけ原文と突き合わせてください。")],
"次の会議メモから議事録を作ってください。\n1）「決定事項」「検討中」「宿題（担当者と期限）」に分ける\n2）金額・期限・担当者・固有名詞は必ず残す\n3）原文にないことは足さない\n\n（ここに会議メモ。個人情報は伏せる）",
"onegai",
[("録音の文字起こしからでも作れますか？","作れます。発言者の取り違えが起きやすいので、決定事項の発言者は確認してください。"),
("長会議でも一度に渡していいですか？","議題ごとに分けると正確になります。"),
("議事録の長さは？","決定事項が一目で分かる長さにし、詳細は別添にしてください。")]),
("excel-error","Excelの数式エラーはAIにどう聞く？#N/A・#VALUE!の原因切り分け",
"Excelの#N/Aや#VALUE!エラーをAIに聞く聞き方。型の違い、空白、完全一致の指定など原因の切り分け順。",
"答え：エラー表示だけでなく、式・表の見出し・サンプル・本来の結果を渡してください。#N/Aは多くの場合、探す値が見つからないか、数値と文字列の型が違うことが原因です。",
[("#N/Aは「見つからない」の合図です","Microsoft公式サポートでも、#N/Aは数式が探す値を見つけられないときに起きると説明されています（出典：<a href=\"https://support.microsoft.com/en-us/excel/how-to-correct-a-n-a-error\" target=\"_blank\" rel=\"noopener\">Microsoft Support「How to correct a #N/A error」</a>）。検索値が範囲の左端の列にあるか、完全一致の指定があるかを確認してください。"),
("型と空白を先に疑ってください","見た目が同じ数字でも、文字列として保存されていると一致しません。前後の空白も別の値になります。AIに聞く前に、この2つを確認してください。"),
("AIには切り分けの順番を聞いてください","直った式だけもらうより、原因候補を順番に確認する形が再発を防ぎます。表のサンプルは個人情報をダミーにして渡してください。")],
"Excelの数式エラーです。原因を切り分ける順番で教えてください。\nエラー表示：（#N/Aなど）\n使っている式：（式）\n表の見出しとサンプル：（見出し＋3行、個人情報はダミー）\n本来の結果：（期待する値）",
"onegai",
[("IFERRORで消してしまっていいですか？","原因を直してから、見つからない行の表示として使うのが安全です。"),
("表全体を貼っていいですか？","見出しと数行で十分です。個人情報はダミーにしてください。"),
("エラーが一部だけ出ます","型や空白が混ざっている行が疑わしいです。その行の値を比べてください。")]),
("learning-off","ChatGPTの学習をオフにする設定｜個人情報を入れる前に確認すること",
"ChatGPTに学習させない設定の場所と、履歴削除・一時チャットとの違い。個人情報を入れる前の確認手順。",
"答え：個人向けプランでは、設定の「データコントロール」でモデル改善への利用をオフにできます。履歴を消すこととは別の設定なので、両方を確認してください。",
[("設定の場所は「データコントロール」です","プロフィールから設定を開き、データコントロールの中のモデル改善に関する項目をオフにしてください。項目名は画面更新で変わることがあるため、近い名前の項目を探してください。"),
("学習オフと履歴削除は別です","学習をオフにしても保存済みのチャットは残ります。逆に履歴を消しても学習の設定は変わりません。目的に合わせて両方を確認してください。"),
("会社で使う場合は所属先のルールが優先です","法人向けプランでは扱いが異なる場合があります。社外秘や個人データは、許可と設定を確認してから入力してください。個人情報保護委員会の注意喚起も参考になります（出典：<a href=\"https://www.ppc.go.jp/files/pdf/230602_alert_generative_AI_service.pdf\" target=\"_blank\" rel=\"noopener\">個人情報保護委員会</a>）。")],
"次の文章を、個人が特定されない形に直してください。名前・会社名は消し、人数や時期は幅を持たせてください。\n\n（ここに文章）",
"privacy",
[("無料版でもオフにできますか？","個人向けプランでは設定から切り替えられます。画面の項目名を確認してください。"),
("オフにすれば何でも入れていいですか？","いいえ。所属先のルールと、特定される組み合わせの点検は別に必要です。"),
("一時チャットとの違いは？","一時チャットは履歴に残さない使い方で、学習設定とは別の仕組みです。")]),
("fake-app","生成AIアプリの公式の見分け方｜偽アプリを避ける3つの確認",
"ChatGPTやGeminiの偽アプリを避ける確認方法。公式サイトから進む、開発元名を見る、課金画面を確認する。",
"答え：アプリは公式サイトの案内からストアへ進み、開発元名が公式と一致するか確認してください。検索広告の似た名前から入れないことが一番の対策です。",
[("入口を公式サイトに固定してください","ストア内検索の上位や広告には、似た名前の別アプリが混ざることがあります。各社の公式サイトにあるアプリ案内から進んでください。"),
("開発元名とレビューの中身を見てください","開発元が公式の会社名と一致するか、レビューに課金の不満が集中していないかを確認してください。ダウンロード数だけで判断しないでください。"),
("課金画面で一度止まってください","無料のはずなのに高額な定期課金を求められたら、その場で閉じてください。公式の料金は各社の料金ページで確認できます。")],
"このアプリが公式かどうか確認したいです。確認すべき項目をチェックリストにしてください。\nアプリ名：（名前）\n開発元：（表示名）\n課金表示：（金額と期間）",
"privacy",
[("似た名前のアプリは全部偽物ですか？","全部ではありませんが、公式と誤認させるものがあります。開発元で判断してください。"),
("ブラウザで使うのは安全ですか？","公式ドメインであることを確認してください。URLの綴り違いに注意してください。"),
("課金してしまったら？","ストアの定期購入管理から解約し、必要なら返金手続きを確認してください。")]),
("chatgpt-work-first","ChatGPTを仕事で最初に試すこと｜初心者が外さない3つの業務",
"ChatGPTを仕事で最初に試す業務の選び方。返信文・要約・候補出しから始め、事実確認の分担を決める。",
"答え：最初は返信文の下書き、要約、候補出しの3つから試してください。答え合わせができて、間違えても損害が小さい業務が入口です。",
[("最初に試す業務の条件","自分で良し悪しを判断できること、個人情報や社外秘を入れなくて済むこと、繰り返し発生すること。この3条件を満たす業務から始めてください。"),
("調べものは出典確認とセットにしてください","AIの答えには不正確な内容が混ざることがあります。金額・期限・仕様は公式ページで確認する分担を先に決めてください。"),
("うまくいった依頼文を型にしてください","毎回ゼロから頼むと品質がぶれます。相手・目的・条件・出力の形を保存し、次から使い回してください。")],
"仕事でChatGPTを試します。次の業務について、依頼文の型を作ってください。\n業務：（返信文など）\n相手：（関係）\n目的：（得たい結果）\n条件：（守ること）\n出力の形：（箇条書きなど）",
"onegai",
[("会社で使っていいか分かりません","所属先のルールを先に確認してください。許可がない資料は入力しないでください。"),
("有料版から始めるべきですか？","無料版で業務に合うか試してからで構いません。"),
("精度が低いと感じたら？","相手・目的・条件を渡しているか見直してください。型で大きく変わります。")]),
("prompt-copy-work","プロンプトのテンプレート（コピペ）仕事で使う業務別例文",
"仕事で使えるプロンプトのテンプレートを業務別に紹介。返信文・要約・Excel・比較のコピペ例文と使い方。",
"答え：テンプレートは「相手・目的・条件・出力の形」を空欄にした型が一番使い回せます。業務別の型を保存し、中身だけ差し替えてください。",
[("コピペ例文は、空欄の設計で決まります","完成文をそのまま使う型は、自分の業務に合いません。相手・目的・条件・出力の形を空欄にした型なら、業務が変わっても使えます。"),
("業務別に3型あれば足ります","返信文、要約、比較の3型を先に作ってください。増やすのは、繰り返し発生した業務からで構いません。"),
("型は依頼文メーカーで組み立てられます","当サイトの依頼文メーカーで業務と相手・目的を選ぶと、コピペ用プロンプトが組み上がります。作った型は保存して使い回してください。")],
"次の型で依頼文を作ってください。\n業務：（返信文／要約／比較など）\n相手：（関係）\n目的：（得たい結果）\n条件：（守ること、禁止事項）\n出力の形：（箇条書き／表／字数）\n情報が足りなければ、先に質問してください。",
"onegai",
[("テンプレート集を買う必要はありますか？","自分の業務の3型を作る方が先です。他人の例文集は参考程度にしてください。"),
("型はどのAIでも使えますか？","相手・目的・条件・出力の形は共通して効きます。"),
("型が増えて管理できません","業務名で保存し、使っていない型は消してください。3〜5型で十分です。")]),

('chatgpt-start-free', 'ChatGPTの始め方（初心者・スマホ）無料で最初の1件を任せる手順', 'ChatGPTをスマホで無料で始める手順。公式アプリの見分け方、アカウント登録、最初に任せる仕事と、個人情報を入れる前の設定確認。', '答え：スマホでは公式アプリか公式サイトから無料で始められます。最初は返信文の下書きか短い要約を1つ任せ、うまくいった依頼文を保存してください。有料は、無料の上限に何度も当たってからで十分です。', [('入口は公式から。似た名前のアプリを避けてください', 'ChatGPTはOpenAIのサービスで、無料でも使えます。アプリを入れる場合は、ストアの検索広告や似た名前のアプリではなく、開発元がOpenAIであることを確認してください。登録はメールアドレスやGoogle・Microsoft・Appleのアカウントなどで行い、次回も同じ方法でログインするのが基本です。公式の案内は<a href="https://help.openai.com/en/articles/7730893" target="_blank" rel="noopener">OpenAIヘルプセンター「Data controls in ChatGPT」</a>など、ヘルプセンターで確認できます。'), ('最初の1件は、答え合わせできる仕事にしてください', 'いきなり調べものを丸投げすると、正しいかどうか判断できません。最初は『相手と目的を渡した返信文の下書き』『短い文章の要約（数字・期限・担当者は残す指定つき）』『言い換え』のどれかにしてください。自分の目で良し悪しが分かる仕事で、依頼文の型を1つ作ることが目的です。うまくいった依頼文は、固有名詞だけ空欄にしてメモアプリに保存してください。'), ('個人情報を入れる前に、設定と線引きを確認してください', '名前・会社名・住所・電話番号は入れず、勤務先・役職・時期の組み合わせで特定されないよう条件もぼかしてください。学習への利用に関する設定は、設定画面のデータコントロールで確認できます（上記のOpenAI公式ヘルプ参照）。会社で使う場合は所属先のルールが優先です。スクリーンショットを送る場合は、通知や他の人の名前が写っていないか画面の四隅を先に見てください。')], 'ChatGPTを使い始めたばかりです。次の返信文の下書きを作ってください。\n相手：（関係。例：取引先の担当者）\n目的：（一番伝えたいこと1つ）\n譲れない条件：（期限など）\n文体：丁寧だが堅すぎない\n元の文：（個人情報を消して貼る）', 'onegai', [('スマホだけで始められますか？', '始められます。返信文・要約・言い換えはスマホで十分です。長い資料仕事が増えたらパソコンも併用してください。'), ('無料でどこまでできますか？', '日常的な文章のやり取りは無料で試せます。機能や上限は変わるため、公式ヘルプと画面の表示で確認してください。'), ('登録にクレジットカードは要りますか？', '無料で始める範囲では、まず有料登録をせずに試してください。有料プランを申し込む画面かどうか、金額表示を見てから進めてください。')]),
('ai-what-can-do', 'AI初心者は何ができる？スマホで今日から任せられる仕事10の型', '生成AI初心者がスマホでできること。返信文・要約・表変換・壁打ちなど、答え合わせできる仕事から始める順番と、任せてはいけない仕事。', '答え：AIは『下書き・整形・候補出し・点検』が得意です。返信文、要約、メモの表変換、比較表、壁打ちから始め、判断・事実確認・最終決定は自分で握ってください。', [('任せてよい仕事は、工程の一部です', '具体的には、返信文の下書き、長い文章の要約、バラバラのメモを列が決まった表に変換すること、候補の比較表づくり、提出前の抜け漏れ点検、アイデアの壁打ち（反論役を指定）です。どれも『相手・目的・条件・出力の形』を渡すと安定します。スマホでは音声入力で依頼文を入れる方法も使えますが、固有名詞や数字は送信前に目で確認してください。'), ('任せてはいけない仕事を先に決めてください', '事実の確定（料金・日程・仕様）、金額の計算の最終確認、相手への約束、公開・送信の判断は自分で握ってください。AIの答えはもっともらしく間違うことがあります。調べものは出典を開いて確認する前提にし、出典が開けない主張は使わないでください。'), ('最初の1週間は、同じ仕事を繰り返してください', '毎日違う使い方を試すより、返信文なら返信文を1週間繰り返し、依頼文の型を1つ完成させる方が身につきます。型ができたら、要約、表変換と1つずつ増やしてください。うまくいった依頼文は保存し、次回は中身だけ差し替えます。これが『毎回ゼロから頼む』状態を抜ける近道です。')], '次の仕事を、AIに任せてよい工程と、私が判断すべき工程に分けてください。\n仕事：（内容）\n任せる工程は依頼文の形で、判断が要る工程は質問の形で出してください。', 'onegai', [('パソコンがなくても大丈夫ですか？', '下書き・要約・相談はスマホで十分です。大量の表仕事や長い資料の確認はパソコンが向きます。'), ('何から始めればいいですか？', '自分の目で良し悪しが分かる仕事からです。返信文の下書きか短い要約がおすすめです。'), ('AIの答えをそのまま使っていいですか？', '固有名詞・金額・期限・事実は確認してから使ってください。文面より事実の確認が大事です。')]),
('gemini-howto', 'Geminiの使い方（スマホ）Google連携でGmail・ドライブを活かす手順', 'Geminiをスマホで使う手順と、Gmail・Googleドライブ・カレンダーなどGoogle連携の活かし方。連携を有効にする前の確認点。', '答え：GeminiはGoogleアカウントでスマホアプリから始められます。強みはGmailやドライブなどGoogleのサービスと連携できることで、連携は自分で有効にしてから使ってください。', [('スマホアプリで始め、Googleアカウントでログインしてください', 'GeminiのモバイルアプリはAndroid・iOSの両方にあります。Google公式ヘルプでは、モバイルアプリで文字・音声・画像・カメラを使って相談できること、連携アプリを使えることが案内されています（出典：<a href="https://support.google.com/gemini/answer/14554984" target="_blank" rel="noopener">Google公式ヘルプ「Get started with the Gemini mobile app」</a>）。仕事用アカウントでは管理者の設定で使える範囲が変わるため、会社で使う場合は先に確認してください。'), ('Google連携は、困りごとから逆算して有効にしてください', '連携すると、Gmailの検索・要約、ドライブの資料の要約、カレンダーの確認などが頼みやすくなります。全部を一度に有効にするのではなく、『今週の予定をまとめてほしい』『ドライブのこの資料を要約してほしい』のように、困りごと1つに対して必要な連携だけを有効にしてください。連携の範囲と設定場所は画面更新で変わるため、公式ヘルプの表示に沿って進めてください。'), ('連携したからこそ、送る前の点検が要ります', 'メールや資料を要約させると、個人名・金額・社外秘が含まれることがあります。所属先のルールが優先です。要約結果をそのまま転送せず、数字と固有名詞は原文で確認してください。回答が誤ることもあるため、医療・法律・金融などの専門的判断を単独で任せないでください。')], 'Geminiで次のことを頼みます。情報が足りなければ先に質問してください。\n目的：（例：今週の予定と未返信メールをまとめる）\n範囲：（期間や対象）\n出力の形：（箇条書き、期限順）\n条件：原文にないことは足さない。金額・期限・担当者は必ず残す', 'privacy', [('Geminiは無料で使えますか？', '無料で試せる範囲があります。上限や使える機能はプランで変わるため、公式ヘルプと画面表示で確認してください。'), ('Gmail連携は自動で有効になりますか？', '連携は設定で自分で有効にする前提で考えてください。範囲を確認してから有効にしてください。'), ('iPhoneでも使えますか？', 'iOS向けのGeminiアプリがあります。公式ヘルプの案内に沿って入れてください。')]),
('claude-howto', 'Claudeの使い方｜文章の下書きと長い資料の要約を任せる手順', 'Claudeの始め方と、文章の下書き・推敲・長い資料の要約の頼み方。数字を落とさない要約の指定と、無料版の上限との付き合い方。', '答え：Claudeはブラウザか公式アプリから始められます。文章の下書き・推敲と、長い資料の要約に向く使い方から試し、要約では『数字・期限・担当者は残す』指定を必ず付けてください。', [('始め方はブラウザか公式アプリから', 'ClaudeはAnthropicのサービスです。公式ヘルプでは、話しかけるように自然な言葉で頼むこと、無料プランには利用上限があることが案内されています（出典：<a href="https://support.claude.com/en/articles/8114491-get-started-with-claude" target="_blank" rel="noopener">Anthropic公式ヘルプ「Get started with Claude」</a>）。アプリを入れる場合は開発元を確認し、似た名前のアプリを避けてください。年齢条件など利用条件は公式の案内で確認してください。'), ('文章仕事は『相手・目的・文体』を渡してください', '下書きや推敲では、誰に向けた文章か、何のために使うか、文体（丁寧だが堅すぎない等）を先に渡してください。直してほしい場合は、原文と一緒に『変えてほしくない事実（金額・期限・固有名詞）』を明示すると、勝手な書き換えを防げます。一度で完成を求めず、『もっと短く』『やさしい言葉で』と続けて直すのがコツです。'), ('長い資料の要約は、分類の指定が本体です', '会議メモや資料は、『決まったこと／検討中／宿題（担当者と期限）』に分け、金額・期限・担当者を必ず残し、原文にないことは足さない、と指定してください。個人情報や社外秘が含まれる場合は伏せてから渡し、所属先のルールを優先してください。要約内の数字だけは原文と突き合わせてください。')], '次の文章を要約してください。条件は3つです。\n1）金額・期限・担当者・固有名詞は必ず残す\n2）「決まったこと」「検討中」「宿題」に分ける\n3）原文にないことは足さない\n\n（ここに文章。個人情報は伏せる）', 'onegai', [('無料で使えますか？', '無料プランがありますが利用上限があります。上限に毎日当たるようになってから有料を検討してください。'), ('日本語で頼めますか？', '日本語で頼めます。相手・目的・条件を具体的に書くほど安定します。'), ('資料をそのまま貼っていいですか？', '個人情報や社外秘は伏せ、所属先のルールを優先してください。要点だけを自分の言葉で書き直す方法もあります。')]),
('gemini-claude-doc', 'GeminiとClaudeはどっち？文章・要約で比べる選び方', 'GeminiとClaudeを文章・要約の仕事で比べる選び方。Google連携の有無、同じ原稿での試し比べ手順、併用の考え方。', '答え：Gmailやドライブと連携したいならGemini、文章の下書き・推敲と長い資料の要約を中心にしたいならClaudeから試してください。最後は同じ原稿を両方に渡して、自分の仕事で比べて決めてください。', [('違いは『連携』と『文章仕事の中心』で見てください', 'GeminiはGoogleのサービスと連携できることが強みで、Gmailやドライブの要約・検索と相性がよい使い方です（出典：<a href="https://support.google.com/gemini/answer/14554984" target="_blank" rel="noopener">Google公式ヘルプ</a>）。Claudeは文章の下書き・推敲や長い資料の要約を中心に試しやすい使い方です（出典：<a href="https://support.claude.com/en/articles/8114491-get-started-with-claude" target="_blank" rel="noopener">Anthropic公式ヘルプ</a>）。機能や上限は変わるため、公式の案内で最新を確認してください。'), ('比べ方は、同じ原稿・同じ依頼文で試すことです', '自分の実際の仕事（返信文1本、会議メモ1本）を、同じ依頼文で両方に渡してください。見る場所は、数字と固有名詞が残っているか、文体が相手に合っているか、直しの手間が少ないか、の3点です。他人のランキングより、自分の原稿での直しの少なさが決め手になります。'), ('1つに絞らず、仕事で分ける方法もあります', 'Google連携が要る仕事はGemini、文章を仕上げる仕事はClaude、という分け方もできます。ただし最初は1つに絞って依頼文の型を作る方が身につきます。無料で試せる範囲で比べ、有料は上限に当たる頻度が増えてから検討してください。')], '次の原稿を要約してください。条件は3つです。\n1）金額・期限・担当者・固有名詞は必ず残す\n2）「決まったこと」「検討中」「宿題」に分ける\n3）原文にないことは足さない\n\n（ここに原稿。個人情報は伏せる）', 'onegai', [('どちらが文章がうまいですか？', '原稿と文体で変わります。同じ原稿・同じ依頼文で試し、直しの少なさで決めてください。'), ('両方契約すべきですか？', '最初は無料で比べ、よく使う方だけ有料を検討してください。'), ('要約の正確さはどう確認しますか？', '要約内の金額・期限・固有名詞だけ原文と突き合わせてください。')]),
('ai-3000yen', 'AI料金は月3,000円前後でどれを選ぶ？課金前に確認する5点', 'AIの有料プランを月3,000円前後の予算で選ぶ考え方。料金の具体額は公式で確認する前提で、課金前に見るべき上限・連携・解約条件。', '答え：月3,000円前後の予算なら、まず無料で1週間使い、上限に当たる仕事がはっきりしてから、その仕事が一番楽になる1つだけに課金してください。料金の具体額は変わるため、申し込み前に各社の公式料金ページと画面表示で必ず確認してください。', [('課金の理由は『上限に当たる頻度』で決めてください', '無料で困っていないのに課金しても、使い方は増えません。1週間、返信文・要約・表変換など実際の仕事で使い、『上限で止まった回数』と『止まった仕事の種類』をメモしてください。止まる仕事が文章中心か、Google連携か、画像やファイルかで、選ぶ先が変わります。'), ('比べる観点は5点に固定してください', '1）月額と年払いの条件、税込みかどうか。2）無料との違い（上限・使える機能）。3）自分の仕事との相性（連携・文章・ファイル）。4）解約の方法と、解約後も使える期間。5）学習への利用に関する設定。これらを表にして、公式ページの表示で埋めてください。金額は為替や改定で変わることがあるため、この記事では具体額を断定しません。'), ('課金は1つから。増やすのは型ができてからです', '複数を同時に課金すると、どれが効いているか分からなくなります。まず1つに課金し、依頼文の型を増やしてください。2つ目が必要になるのは、仕事の種類がはっきり分かれたときです。成果や収益を保証するものではないため、課金額は『止まっていた仕事が何分減るか』で判断してください。')], 'AIの有料プランを比べます。次の観点で表を作ってください。金額は推測で埋めず、公式で確認すべき項目として空欄にしてください。\n観点：月額・年払い条件／無料との違い／私の仕事との相性／解約方法／学習設定\n私の仕事：（返信文・要約など、上限で止まった仕事）\n候補：（ChatGPT／Gemini／Claudeなど）', 'onegai', [('月3,000円で足りますか？', 'プランと時期で変わります。具体額は各社の公式料金ページで、税込み表示かどうかも含めて確認してください。'), ('年払いの方が得ですか？', '長く使う確信ができてから検討してください。最初は月単位で試す方が、合わなかったときの損害が小さいです。'), ('無料のままでもいいですか？', '上限で仕事が止まらなければ無料で十分です。止まる頻度が増えてから課金してください。')]),
('work-examples', '生成AIの仕事活用の例｜メール・議事録・資料の下書きを任せる順番', '生成AIを仕事で使う具体例を、メール返信・議事録・資料の下書き・表の整理の順に解説。任せてよい部分と人が確認する部分、コピペできる依頼文つき。', '答え：最初に任せるのは、メール返信の下書き、会議メモから議事録への整形、資料のたたき台の3つです。どれも「ゼロから書く」を「直す」に変える作業で、最終確認を人がすればそのまま業務に入れられます。', [('例1：メールは、要点だけ渡して文面にしてもらう', '「来週火曜に変更をお願いしたい。相手は取引先で関係は良好。理由は社内確認に時間がかかるため」——この3行を渡すだけで、件名・挨拶・本文・締めまでそろった文面が返ってきます。コツは、<strong>伝えたい結論・相手との関係・譲れない条件（期限や金額）</strong>を先に書くことです。逆に、相手の名前や案件名をそのまま貼る前に、社内ルールで外部サービスへ入れてよい情報か確認してください。返ってきた文面は、固有名詞と数字だけ自分の目で照合してから送ります。丁寧すぎる・長すぎると感じたら「半分の長さで」「もう少し柔らかく」と続けて頼めば、その場で直ります。'), ('例2：議事録は、メモを渡して「決定・宿題・保留」に分けさせる', '会議中の走り書きや、録音の文字起こしを渡して「決定事項／誰が何をいつまでに／保留事項」の3つに分けさせると、議事録の骨格が数分でできます。ここで大事なのは、<strong>AIに要約させた内容を、決定の記録として鵜呑みにしない</strong>ことです。特に「誰が担当か」「期限はいつか」は、メモに書かれていないとAIがそれらしく補ってしまうことがあります。出力のあとに「メモに書かれていないことは『未定』と書いて」と条件を付け、担当と期限の欄だけ元のメモと突き合わせてください。社外秘の会議内容は、会社の許可がある環境でのみ扱うのが前提です。'), ('例3：資料は、構成案とたたき台まで。数字と結論は人が持つ', '提案資料や報告書では、「読み手は誰か」「一番伝えたい結論」「入れる材料（箇条書きでよい）」を渡すと、見出し構成と各ページの下書きが返ってきます。自分で白紙から書くより、構成案に「ここは違う」と赤を入れる方が速く、抜け漏れにも気づけます。ただし<strong>売上・件数などの数字、法令や規程の引用、相手先への約束になる表現</strong>は、AIの出力をそのまま使わず、元の資料で確認してください。AIはもっともらしい数字や条文を作ることがあります。役割分担は「構成と文章の下書きはAI、事実と最終判断は人」です。この線を守れば、メール・議事録・資料のどれでも安全に時短できます。')], '次の要点から、仕事でそのまま使える文面の下書きを作ってください。\n相手：（取引先／上司／同僚など、関係性も）\n目的：（一番伝えたい結論を1文で）\n条件：（期限・金額など、変えてはいけないこと）\n要点：（箇条書きで3〜5個）\n出力の形：（件名＋本文／決定・宿題・保留の表／見出し構成＋下書き）\n情報が足りなければ、勝手に補わず先に質問してください。', 'onegai', [('仕事でAIを使うとき、最初に何を任せるのが安全ですか？', 'メール返信の下書きと、自分のメモの整形です。どちらも最終確認を自分ででき、間違っていても送る前に直せます。'), ('議事録をAIに作らせて、そのまま配っていいですか？', '担当者と期限、決定事項の3点は元のメモと照合してから配ってください。メモにない内容をAIが補うことがあります。'), ('会社の情報をAIに入れてもいいですか？', '所属先のルールが優先です。許可のある環境・範囲を確認し、判断に迷う情報は入れず、要点だけを自分の言葉で書き直してください。')]),
('office-efficiency', 'AIで業務効率化｜事務作業のどこから任せると時短になるか', '事務作業の業務効率化にAIを使う方法。転記・集計・文書作成・確認作業のうち、AIが効く作業と効かない作業の見分け方と進め方を解説します。', '答え：効くのは「文章を書く・整える・分ける」作業です。転記や計算そのものはExcelや既存システムの方が正確で、AIは式の相談・チェックリスト作り・下書きで横から支えるのが正しい分担です。', [('まず棚卸し：自分の事務作業を4つに分ける', '1週間の作業を書き出し、<strong>①文章を作る（メール・報告書・案内文）②情報を整える（メモの表化・議事録・要約）③転記・集計する（入力・計算・突合）④確認する（抜け漏れ・誤字・期限チェック）</strong>に分けてください。AIが直接速くするのは①と②です。③は、AIに式や手順を教えてもらってExcel側で自動化するのが安全で、数字そのものをAIに計算させると、もっともらしい誤りが混ざります。④は「提出前チェックリストを作らせる」「文章の誤字と表記ゆれを見させる」形で効きます。棚卸しをせずに全部任せようとすると、確認の手間が増えてかえって遅くなります。'), ('効く使い方：型を作って、毎回同じ頼み方をする', '時短が積み上がるのは、単発の相談ではなく型です。たとえば週次報告なら「今週の実績（箇条書き）／来週の予定／困っていること」を渡すと報告書の形で返す、という依頼文を保存しておきます。問い合わせ返信なら、よくある質問への回答文の下書きを型にします。うまくいった依頼文は、固有名詞だけ空欄にしてメモアプリ等に残してください。次からは中身を差し替えるだけになり、頼む時間そのものが数十秒になります。型が3つできると、毎週繰り返す作業の多くが「書く」から「直す」に変わります。'), ('効かない使い方と、導入の順番', '注意したいのは、<strong>正確さがそのままお金や契約に直結する作業</strong>です。請求金額の計算、契約書の条項判断、法令の解釈は、AIの答えを根拠にせず、元の資料や専門家で確認してください。AIは下調べや論点の洗い出しには使えますが、最終判断の材料にはなりません。進め方は、①繰り返しの多い文章作業を1つ選ぶ、②型を作って2週間使う、③確認にかかる時間も含めて速くなったか見る、④次の作業へ広げる、の順です。会社で使う場合は、使ってよいサービスと入れてよい情報の範囲を先に確認してください。個人の工夫の範囲でも、社外秘や個人情報は入れないのが前提です。')], '私の事務作業のうち、AIに任せると時短になるものを仕分けてください。\n作業の一覧：（1週間で繰り返す作業を箇条書きで）\nそれぞれについて、①AIに直接任せられる ②AIに相談しながらExcel等で自動化すべき ③人がやるべき、のどれかと理由を表にしてください。\n最後に、最初に型を作るべき作業を1つだけ提案してください。', 'onegai', [('事務作業の効率化は、どこから始めるのがいいですか？', '毎週繰り返す文章作業を1つ選び、依頼文の型を作ることです。転記や計算はExcel側の自動化をAIに相談する形が安全です。'), ('数字の集計をAIに任せていいですか？', '計算そのものは任せず、式や集計手順を教えてもらって表計算ソフトで実行してください。AIの計算結果には誤りが混ざることがあります。'), ('時短になったか、どう測ればいいですか？', '確認・修正の時間まで含めた所要時間で比べてください。下書きが速くても直しに時間がかかる作業は、型の見直しが必要です。')]),
('ask-quality', 'ChatGPTへの頼み方｜回答の質が上がる5つの渡し方', 'ChatGPTの回答が的外れになる原因と、質が上がる頼み方。相手・目的・条件・出力の形・先に質問させる、の5点を具体例つきで解説します。', '答え：回答の質は、質問の上手さではなく「材料の渡し方」で決まります。相手・目的・条件・出力の形の4点を渡し、情報が足りなければ先に質問させる——この型で的外れは大きく減ります。', [('外れる原因は、AIが知らない前提を勝手に補うこと', '「いい感じの文章にして」と頼むと、AIは宛先も目的も分からないまま、平均的な文章を返します。これが「使えない」と感じる正体です。AIはあなたの職場の事情、相手との関係、期限を知りません。知らない部分は、それらしく補って答えます。だから頼み方の改善とは、<strong>AIが補ってしまう部分を、先に自分で埋めて渡すこと</strong>です。長く書く必要はありません。相手（誰に向けたものか）、目的（何のためか）、条件（守ること・変えないこと）、出力の形（箇条書き／表／300字以内など）の4点を、各1行で足すだけで返答は別物になります。'), ('効く一文：「情報が足りなければ、先に質問してください」', '4点を渡しても、材料が足りない場面はあります。そのときにAIが勝手に補うのを止めるのが、この一文です。付けると、AIは「期限はいつですか」「相手は社外ですか」と聞き返してきます。面倒に見えますが、的外れな回答を3回直すより、質問に1回答える方が速いのが実務の実感です。もう1つ効くのが、<strong>悪い例・良い例を1つ見せる</strong>ことです。「前回うまくいった文章はこれです。同じ調子で」と渡すと、説明を重ねるより早く好みに寄ります。逆に、条件を増やしすぎると回答が窮屈になるので、譲れない条件だけに絞ってください。'), ('返答がずれたときの直し方', '1回で完璧を狙わず、直し方を使い分けてください。方向が違うときは「前提が違います。相手は社外ではなく上司です」と前提を訂正します。長さや調子が違うときは「半分の長さで」「もっと柔らかく」と調整を頼みます。内容が薄いときは「具体例を2つ足して」「反対意見も挙げて」と深掘りを頼みます。何度直してもずれる場合は、会話が長くなって前提が混ざっていることがあるので、新しい会話で4点を渡し直す方が速いです。うまくいった頼み方は、固有名詞を空欄にして保存し、次回の型にしてください。型が貯まるほど、頼む時間も直す時間も減ります。')], '次の依頼に答えてください。情報が足りなければ、勝手に補わず先に質問してください。\n相手：（誰に向けたものか、関係性も）\n目的：（何のために使うか、一番伝えたいこと）\n条件：（期限・金額など変えてはいけないこと、避けたい表現）\n出力の形：（箇条書き／表／短文など、長さの目安も）\n依頼：（やってほしいこと）\n材料：（元になるメモや文章。個人情報や社外秘は伏せて）', 'onegai', [('プロンプトの型を覚える必要がありますか？', '暗記は不要です。相手・目的・条件・出力の形の4点を毎回1行ずつ書く習慣と、うまくいった依頼文の保存で十分です。'), ('長い依頼文を書くのが面倒です。短くできませんか？', '型を保存して中身だけ差し替える形にすれば、毎回の入力は数行です。短い一言を何度も直すより合計時間は短くなります。'), ('ChatGPT以外でも同じ頼み方が効きますか？', 'はい。相手・目的・条件・出力の形を渡し、先に質問させる型は、GeminiやClaudeでも共通して効きます。')]),
('privacy-company', 'AIに個人情報を入れていい？会社で使うときの線引きと確認先', '会社で生成AIを使うとき、個人情報を入れてよいかの線引き。個人情報保護委員会の注意喚起と、社内ルール・利用規約の確認順序を解説します。', '答え：会社の許可と利用目的の範囲内かどうかで決まります。個人情報を含む入力は、本人の同意や学習に使われないことの確認が前提で、迷ったら入れずに要点だけを書き直してください。', [('公的な注意喚起が示す前提', '個人情報保護委員会は、生成AIサービスの利用に関する注意喚起の中で、事業者が個人情報を含むプロンプトを入力する場合は、特定された利用目的を達成するために必要な範囲内であることを確認するよう求めています。また、本人の同意なく個人データを入力し、応答以外の目的で取り扱われる場合は、個人情報保護法に違反する可能性があるため、サービス提供者が機械学習に利用しないこと等を十分に確認するよう示しています（<a href="https://www.ppc.go.jp/files/pdf/230602_alert_generative_AI_service.pdf" target="_blank" rel="noopener">個人情報保護委員会「生成AIサービスの利用に関する注意喚起等」</a>）。つまり「便利だから入れる」ではなく、<strong>利用目的の範囲・同意・学習利用の有無</strong>の3点がそろって初めて検討できる、というのが公的な前提です。'), ('会社で確認する順番：社内ルールが最優先', '実務の確認順序は、①所属先のAI利用ルール（使ってよいサービス・入れてよい情報の区分）、②そのサービス・プランの利用規約とプライバシーポリシー（入力が学習に使われるか、保存期間はどれくらいか）、③扱う情報が個人情報に当たるか、の順です。会社のルールで禁止されている入力は、規約上問題がなくても行わないでください。逆に、会社が契約した法人向け環境では、個人向け無料版とデータの扱いが異なる場合があります。個人のアカウントで業務情報を扱うのは、ルールの有無にかかわらず避けるのが安全です。確認先が分からない場合は、情報システム部門や個人情報の管理担当に聞くのが近道です。'), ('入れずに済ませる書き換えの手順', '多くの相談は、個人情報を入れなくても成立します。手順は、1）氏名・住所・電話・メール・顧客番号を消す、2）勤務先・役職・時期など、組み合わせで特定できる条件をぼかす（「従業員30人の唯一の経理」→「小規模な会社の事務担当」）、3）相談の本筋に関係ない事情は落とす、4）送る前に文章全体を読み直す、です。要配慮個人情報（病歴など）に触れる相談は、特に慎重に扱い、原則として入力しないでください。スクリーンショットを送る場合は、通知・タブ・ファイル名など画面の端の写り込みも点検してください。判断に迷う情報は「入れない」が正解で、要点だけを自分の言葉で書き直せば、AIの助けは十分に受けられます。')], '次の文章を、個人が特定されない形に書き直してください。\n・氏名・会社名・住所・連絡先は消す\n・勤務先の規模・役職・時期など、組み合わせで特定できる条件は幅を持たせる\n・相談の本筋に関係ない事情は落とす\n書き直した文章と、どこをどうぼかしたかの説明を分けて出してください。\n\n（ここに文章。ただし、元の文章自体に実名や連絡先が含まれる場合は、貼る前に自分で伏せてください）', 'privacy', [('名前を消せば、会社の顧客情報を入れていいですか？', 'いいえ。利用目的の範囲、本人の同意、学習に使われないことの確認と、社内ルールの許可が前提です。迷ったら入れないでください。'), ('法人向けプランなら何を入れてもいいですか？', 'データの扱いはプランや契約で異なります。会社のルールと契約内容を確認し、許可された範囲でのみ入力してください。'), ('個人情報かどうか判断できない情報はどうしますか？', '入れずに、要点だけを自分の言葉で書き直してください。確認は情報システム部門や個人情報の管理担当が確実です。')]),
('confidential-line', '生成AIに社外秘を入れていい？線引きの決め方と安全な使い方', '社外秘・機密情報を生成AIに入れてよいかの線引き。情報の区分、入れてよい形への書き換え、会社に確認すべき点を実務目線で解説します。', '答え：社外秘は、会社が許可した環境・範囲でのみ扱うのが原則です。許可が確認できない情報は入れず、固有名詞と数字を伏せた「型の相談」に書き換えれば、助けを受けながら守れます。', [('線引きは「情報の区分 × 環境の許可」で決まる', 'まず自社の情報区分（公開可／社内限り／社外秘／極秘など）と、AI利用ルールを確認してください。同じ社外秘でも、会社が契約しデータの扱いが定められた環境と、個人の無料アカウントでは意味がまったく違います。経済産業省・総務省の<a href="https://www.soumu.go.jp/main_content/001064299.pdf" target="_blank" rel="noopener">「AI事業者ガイドライン」</a>でも、プライバシー保護やセキュリティ確保はAI利用者に求められる取組として整理されています。実務の判断は、①その情報の区分は何か、②使う環境は会社が許可しているか、③入力が学習や第三者提供に使われないことが確認できるか、の3点です。1つでも不明なら、入れない側に倒してください。'), ('入れずに相談する「型への書き換え」', '社外秘の中身そのものを渡さなくても、相談は成立します。たとえば「取引先A社の来期の単価交渉の方針を考えたい」は、会社名・金額・時期を伏せて「長年の取引先との価格交渉で、関係を壊さずに条件を見直す進め方を、一般論として整理して」と書き換えられます。資料の構成相談なら、実データの代わりに見出しだけを渡します。文章の添削なら、固有名詞を「当社」「先方」に置き換え、数字は桁をぼかします。ポイントは、<strong>AIに必要なのは中身の正確さではなく、構造と進め方</strong>であることが多い、という点です。書き換えた文章を送る前に、伏せ漏れがないか読み直してください。'), ('やってはいけないことと、事故を防ぐ習慣', '避けるべきは、個人アカウントでの業務情報の入力、ファイルの丸ごとアップロード、スクリーンショットの無点検送信です。ファイルには本文以外の情報（作成者名・変更履歴・非表示シート等）が含まれることがあります。習慣として、送る前に「この文章が社外に出たら困るか」を1秒考え、困るなら書き換えるか止める、を徹底してください。すでに許可なく入力してしまった場合は、自己判断で隠さず、速やかに上司や情報セキュリティ担当へ報告してください。早い報告が被害を小さくします。線引きに迷う場面が繰り返されるなら、個人の判断に頼らず、部門として「入れてよい情報の例・ダメな例」を文書化するよう提案するのが、組織としての正しい一手です。')], '次の相談を、社外秘や固有名詞を含まない「一般論の相談」に書き換えてください。\n・会社名・人名・案件名は「当社」「先方」などに置き換える\n・金額・時期・数量は伏せるか、幅を持たせる\n・相談の構造（何を決めたいか、選択肢は何か）は残す\n書き換えた相談文だけを出してください。\n\n（ここに相談の要点。実名や具体的な数字は、貼る前に自分で伏せてください）', 'privacy', [('社内限りの資料なら、個人のAIアカウントに入れていいですか？', '会社の許可がない限り避けてください。環境ごとにデータの扱いが異なり、個人アカウントは会社の管理外になります。'), ('固有名詞を伏せれば、社外秘の相談をしてもいいですか？', '中身が特定できない形への書き換えができていれば、一般論の相談として扱えます。伏せ漏れの点検と社内ルールの確認が前提です。'), ('間違えて入力してしまったらどうしますか？', '隠さず、速やかに上司や情報セキュリティ担当へ報告してください。入力した内容と日時を伝えると、対応が早くなります。')]),
('free-vs-paid', 'ChatGPT無料版と有料版の違い｜課金する境目はどこか', 'ChatGPTの無料版と有料版の違いを、利用上限・使える機能・仕事での必要性から解説。料金の具体額は公式ページでの確認を促し、課金の境目を示します。', '答え：境目は「無料版の上限に、仕事の途中で何度も当たるかどうか」です。日常の相談と下書きは無料版で試せます。上限や機能不足で作業が止まる頻度が増えたら、有料版を検討してください。', [('違いの本体は、上限と使える機能の幅です', '無料版と有料版の違いは、大きく「利用できる回数・量の上限」「使えるモデルや機能の幅」「ファイルや画像など扱える入力の範囲」に集約されます。プランの構成や各上限、料金は改定されることがあるため、具体的な金額や条件は契約前に必ず公式ページで確認してください（<a href="https://chatgpt.com/ja-JP/pricing/" target="_blank" rel="noopener">ChatGPT公式「プランと料金」</a>）。有料版にも複数の段階があり、個人向けと法人向けでは管理機能やデータの扱いも異なります。「有料にすれば全部無制限」ではないので、自分が当たっている上限が、どのプランでどう広がるのかを公式の比較表で確かめてから決めるのが確実です。'), ('無料版で十分な人、足りなくなる人', '無料版で十分なのは、週に数回の相談、メールや文章の下書き、調べものの入口、といった使い方です。まず無料版で、自分の業務の型が作れるか試してください。足りなくなるのは、長い資料を何度も読み込ませる、ファイルや画像を頻繁に扱う、1日に何十回も相談して上限で作業が止まる、といった使い方です。判断の目安は単純で、<strong>「上限に当たって仕事が止まった回数」を2週間数える</strong>ことです。ほぼ当たらないなら無料版のままで問題ありません。週に何度も止まるなら、その待ち時間と比べれば有料版の検討に値します。機能の新しさではなく、自分の詰まりの頻度で決めてください。'), ('課金前に確認すること、会社で使う場合の注意', '課金前に、①公式ページで現在の料金と上限、②解約の方法と更新のタイミング、③支払い方法、を確認してください。料金は為替や改定で変わることがあるため、古い記事の金額を前提にしないでください。会社で使う場合は、個人で課金する前に、会社のAI利用ルールと経費の扱いを確認してください。法人向けプランは、メンバー管理やデータの扱いが個人向けと異なる場合があり、業務情報を扱うなら会社の契約環境が前提になります。また、課金しても回答の正確さが保証されるわけではありません。数字・法令・契約に関わる内容は、有料版でも元の資料で確認する習慣を続けてください。')], 'ChatGPTの有料版に課金すべきか判断したいです。次の使い方をもとに、無料版で足りるか、有料版を検討すべきかを理由つきで整理してください。料金や上限の具体的な数値は断定せず、公式ページで確認すべき項目として挙げてください。\n使い方：（1日の相談回数、ファイルや画像の扱い、長い資料の読み込みの有無）\n上限に当たって困った回数：（直近2週間で何回くらいか）\n会社利用か個人利用か：（どちらか）', 'onegai', [('無料版と有料版で、回答の正確さは変わりますか？', '使えるモデルや機能の幅は広がりますが、正確さが保証されるわけではありません。重要な内容は元の資料で確認してください。'), ('料金はいくらですか？', 'プランや時期で変わるため、契約前にChatGPT公式の料金ページで現在の金額と条件を確認してください。'), ('会社で使うなら個人で課金していいですか？', '先に会社のAI利用ルールと経費の扱いを確認してください。業務情報を扱う場合は、会社の契約環境が前提になることがあります。')]),
('sidejob-smartphone-jobs', 'AI副業はスマホだけでできる仕事から始める｜向く仕事・向かない仕事の分け方', 'AI副業をスマホだけで始めるための仕事選び。文章系でできること、パソコンが要る作業、最初の見本づくりまでを具体的に解説します。', '答え：スマホだけで始められるのは、文章の下書き・要約・言い換え・提案文づくりのような「読んで書く仕事」です。大量の表仕事や細かい画像確認が要る仕事は後回しにし、まず見本を3本作ってください。', [('スマホに向く仕事は「読んで書く」ものに絞ってください', 'スマホで無理なく回せるのは、記事やSNS投稿の下書き、長文の要約、既存文の言い換え・校正、募集への提案文づくりなど、画面で読み切れて短く書ける仕事です。逆に、数百行の表の整形、細部まで見る画像加工、複数ファイルを同時に開く作業はスマホだと確認漏れが増えます。最初は向く仕事だけに絞り、受注できてから道具を足してください。'), ('最初の見本は、応募先に合わせて3本作ってください', '見本がないまま応募しても、相手は仕上がりを想像できません。狙う仕事の募集文を3件読み、それぞれに近い題材で短い見本を作ってください。AIに下書きさせたら、事実・数字・固有名詞は自分の目で確認し、言い回しを自分の言葉に直します。見本の最後に「制作時間」と「直した点」を1行添えると、確認までできる人だという印象になります。'), ('クライアントの情報は、そのままAIに入れないでください', '依頼文や資料には、相手の会社名・担当者名・未公開の数字が含まれがちです。AIに相談する前に名前を伏せ、数字は幅を持たせてください。個人情報保護委員会も、生成AIへ個人情報を入力する際のリスクと利用規約の確認を注意喚起しています（出典：<a href="https://www.ppc.go.jp/files/pdf/230602_alert_generative_AI_service.pdf" target="_blank" rel="noopener">個人情報保護委員会「生成AIサービスの利用に関する注意喚起等」</a>）。収益や受注を保証するものではありません。')], 'AI副業の見本を作ります。次の条件で短い見本の下書きを作ってください。\n分野：（記事の下書き／要約／言い換え など）\n題材：（応募先の募集に近い題材）\n読者：（誰に向けた文章か）\n条件：事実として断定できないことは書かず、確認が必要な箇所には［要確認］と付けてください。長さはスマホで読み切れる分量にしてください。', 'privacy', [('スマホだけで本当に始められますか？', '文章系の仕事は始められます。作業量や確認の細かさが増えたら、パソコン併用を検討してください。'), ('どの仕事から狙うのが安全ですか？', '自分で良し悪しを判断できる仕事です。答え合わせができない分野は、見本の段階でも外れます。'), ('有料プランは最初から必要ですか？', 'まず無料版で見本を作ってください。上限に当たる頻度が増えてから検討する順番が安全です。')]),
('sidejob-first-job', 'AI副業で稼げない原因は応募の前にある｜最初の1件までの直し方', 'AI副業で稼げない・応募が通らない原因の切り分け。見本不足、提案文の型、応募先の選び方を、最初の1件までの順番で解説します。', '答え：稼げない原因の多くはAIの性能ではなく、見本がないこと、提案文が自己紹介から始まること、応募先が広すぎることです。応募数を増やす前に、この3つを直してください。', [('原因は「見本・提案文・応募先」の3つに分けてください', '返信が来ないとき、やみくもに応募数を増やすと改善点が見えなくなります。まず切り分けてください。見本は応募先の題材に近いか。提案文は相手の困りごとから始まっているか。応募先は自分の見本で答えられる範囲か。この3点のどれが弱いかで、直す場所が決まります。'), ('最初の1件は、単価より「答えられる確実さ」で選んでください', '高単価の募集は競争も要求も高く、実績ゼロでは通りにくいのが実情です。最初は、募集文の困りごとが具体的で、自分の見本でそのまま答えられる案件を選んでください。納品して評価が1つ付くと、次の応募で見本と実績の両方を示せるようになります。'), ('納品前の確認を省くと、2件目が来ません', 'AIの出力をそのまま納品すると、事実の誤りや数字のずれで直しが増え、継続につながりません。納品前に、固有名詞・数字・リンクを1つずつ確認し、言い回しを相手の媒体に合わせてください。確認の手間こそが、AIを使う人同士の差になります。収益や受注を保証するものではありません。')], 'AI副業の応募が通らない原因を切り分けてください。\n私の見本：（3本の題材と長さ）\n提案文：（貼る。相手の名前は伏せる）\n応募先の募集文：（貼る）\n観点は、見本の近さ・提案文の冒頭・応募先との相性の3つです。直すべき順番で指摘してください。', 'onegai', [('応募数を増やせば通りますか？', '見本と提案文が弱いままでは、数を増やしても同じ結果になりがちです。先に3点を直してください。'), ('実績ゼロでも選ばれますか？', '題材の近い見本と、相手の困りごとに答える提案文があれば、最初の1件は狙えます。保証はできません。'), ('単価の安い案件から始めるべきですか？', '最初は答えられる確実さを優先してください。評価が付いてから単価の高い案件へ広げます。')]),
('proposal-template', 'ChatGPT副業の提案文テンプレート｜自己紹介から始めない書き方', 'ChatGPTを使った副業の提案文テンプレート。相手の困りごとから始める構成、見本の添え方、そのまま使える型と依頼文。', '答え：提案文は「相手の困りごとへの答え→見本→進め方と納期→確認の約束」の順で書いてください。自己紹介から始める提案文は、相手に読む理由を与えません。', [('冒頭1文で「募集文を読んだ」と伝えてください', '相手が最初に見るのは、この人が募集内容を理解しているかどうかです。「貴社の〇〇という課題について、△△の形で対応できます」のように、募集文の困りごとを自分の言葉で言い直して始めてください。誰にでも送れる文章だと分かる提案は、その時点で候補から外れます。'), ('見本は、説明より先に置いてください', '「丁寧に対応します」より、題材の近い見本1本の方が説得力があります。提案文の中では、見本の題材と長さを1行で紹介し、すぐ読める形で添えてください。見本が応募先と遠い場合は、その案件向けに短い試作を1つ作る方が近道です。'), ('最後に、確認と納期の約束を具体的に書いてください', 'AIを使う仕事で相手が不安なのは、事実確認を省かれることです。「固有名詞と数字は納品前に確認します」「初稿は〇日以内」など、確認の手順と日付を具体的に書いてください。漠然とした誠意より、手順の明示が選ばれる理由になります。')], '副業の提案文の下書きを作ってください。構成はこの順番です。\n1）相手の困りごとへの答え（募集文を言い直す）\n2）見本の紹介（題材と長さ）\n3）進め方と納期\n4）事実確認の約束\n募集文：（貼る。相手の名前は伏せる）\n私の見本：（題材と長さ）\n自己紹介から始めないでください。', 'onegai', [('テンプレートをそのまま送っていいですか？', '冒頭の困りごとの言い直しだけは、案件ごとに必ず書き換えてください。そこが型とコピペの境目です。'), ('提案文の長さはどれくらいですか？', 'スマホでスクロールせずに要点が分かる長さが目安です。詳しい経歴はプロフィール側に置いてください。'), ('AIを使っていると書くべきですか？', '募集側のルールが優先です。禁止や申告の指定があれば従い、確認手順は正直に書いてください。')]),
('note-follower', 'noteはフォロワーが少なくても有料記事が売れる｜検索と導線の作り方', 'noteフォロワーが少なくても有料記事が売れる仕組み。検索から来る読者への導線、無料記事の詰まった節への置き方、実測数字つき。', '答え：フォロワーの多さより、検索で困って来た読者が詰まった節の直後に有料記事へのリンクがあるかどうかです。置く場所を直せば、少ないフォロワーでも購入は起きます。', [('買うのはフォロワーではなく、困っている検索読者です', '有料記事を買う人は、書き手を応援したい人より、今まさに詰まっていて解決策が欲しい人です。無料記事は、その詰まりの言葉をタイトルと見出しに入れて検索から来てもらい、詰まった節の直後に有料記事へのリンクを置いてください。記事の最後に置くだけでは、必要な人に届きません。'), ('実測では、フォロワー48人でも購入がありました', '当サイト運営者の実測では、フォロワー48人、直近1ヶ月の売上8,820円、PV42,936、購入は11月4件・12月9件でした。フォロワーが少なくても、検索から来た読者に導線が届けば購入は起きる、という一例です。同じ結果を保証するものではありません。大事なのは数字の真似ではなく、導線の置き場所を点検することです。'), ('無料記事は「詰まりの言語化」から書き始めてください', '読者は自分の困りごとが言葉になっている記事を読み進めます。冒頭で「〇〇で止まっていませんか」と詰まりを名指しし、判断材料を無料で渡し、手順の本体は有料範囲に置いてください。無料で全部説明すると、買う理由が消えます。')], 'note無料記事の導線を点検してください。\n観点：1）タイトルと見出しに読者の詰まりの言葉が入っているか 2）有料記事へのリンクが詰まった節の直後にあるか 3）無料で渡しすぎていないか\n指摘は場所と理由を添えてください。\n記事：（貼る）', 'onegai', [('フォロワーを増やすのが先ですか？', '並行で構いませんが、先に直すべきは導線です。来た読者に届かなければ、フォロワーが増えても売れません。'), ('無料記事は何本必要ですか？', '本数より、詰まりごとに1本あるかどうかです。困りごとの言葉で検索される記事を増やしてください。'), ('値下げすれば売れますか？', '買う理由が増えなければ売れません。先に置き場所と無料部分を直してください。')]),
('note-free-part', 'note無料部分の書き方と有料ラインの切り方｜判断材料は渡し、手順は有料へ', 'note有料記事の無料部分の書き方。有料ライン（有料エリア設定）の切り位置、無料で渡す範囲と有料に残す範囲の分け方。', '答え：無料部分では「読者の詰まり」と「判断材料」を渡し、有料ラインは手順の本体の手前で切ってください。無料で全部説明すると買う理由が消え、早すぎる切り方は不信感を生みます。', [('無料部分の役割は、売り込みではなく判断材料です', '読者は無料部分で「この記事は自分の詰まりに答えているか」「この先に手順があるか」を判断します。冒頭で詰まりを言語化し、全体の地図（何が分かるか）を渡してください。煽り文句より、目次と到達点の明示の方が購入につながります。'), ('有料ラインは「手順の本体の手前」で切ってください', '切る位置の目安は、判断材料を渡し終えた直後、具体的な手順・数字の表・テンプレートが始まる手前です。無料部分が短すぎると中身が見えず、長すぎると手順まで渡してしまいます。切った直後の見出しが「この先で手に入るもの」になっているか確認してください。'), ('価格の納得感は、無料部分で作ってください', '読者は価格そのものより、払う理由が分かるかどうかで決めます。無料部分の末尾で、有料範囲に入っている手順・表・型を具体的に列挙してください。「詳しくは有料で」だけでは理由になりません。列挙が具体的なほど、価格は判断しやすくなります。')], 'note有料記事の無料部分を点検してください。\n観点：1）冒頭で読者の詰まりが言語化されているか 2）判断材料が渡されているか 3）有料ラインの直後に、手に入るものが具体的に列挙されているか\n指摘は場所と理由を添えてください。\n無料部分：（貼る）', 'onegai', [('無料部分はどれくらい書けばいいですか？', '詰まりの言語化と判断材料が渡せる長さです。手順まで書き始めたら切り位置を疑ってください。'), ('有料ラインは後から動かせますか？', '編集で位置を変えられます。動かした後は、無料部分の末尾の列挙と合っているか確認してください。'), ('目次は無料部分に入れるべきですか？', '入れてください。全体の地図が見えることが、購入判断の材料になります。')]),
('smartphone-only', '生成AIはスマホだけで使える｜アプリ選びと最初の仕事の任せ方', '生成AIをスマホだけで使う方法。公式アプリの見分け方、無料で始める順番、個人情報を入れないための準備と最初の依頼文。', '答え：生成AIはスマホだけで使えます。各社の公式サイトから案内されているアプリを入れ、最初は返信文か要約のように答え合わせできる仕事を1つ任せてください。', [('アプリは公式サイトの案内から入れてください', 'ストア内検索や広告には、似た名前の別アプリが混ざることがあります。使いたいAIの公式サイトを開き、そこにあるアプリ案内からストアへ進んでください。開発元名が公式の会社名と一致するかも合わせて確認すると、偽アプリを避けやすくなります。'), ('最初の仕事は、答え合わせできるものにしてください', '返信文の下書き、短い文章の要約、言い換えのように、自分で良し悪しを判断できる仕事から始めてください。調べものに使うときは、出典を開いて確認する前提にします。うまくいった依頼文はメモアプリに保存し、次回は中身だけ差し替えて使い回してください。'), ('送る前の準備を先に決めてください', '名前・会社名・住所などの個人情報は入れず、勤務先・役職・時期のような条件の組み合わせもぼかしてください。スクリーンショットを送るときは、通知やタブのタイトルなど画面の端っこの写り込みを先に見てください。個人情報保護委員会も、生成AIへ個人情報を入力する際の注意を呼びかけています（出典：<a href="https://www.ppc.go.jp/files/pdf/230602_alert_generative_AI_service.pdf" target="_blank" rel="noopener">個人情報保護委員会「生成AIサービスの利用に関する注意喚起等」</a>）。')], 'スマホで生成AIを使い始めたばかりです。次の返信文の下書きを作ってください。\n相手：（関係）\n目的：（一番伝えたいこと）\n条件：（譲れないこと）\n文体：丁寧だが堅すぎない\n元の文：（個人情報を消して貼る）', 'privacy', [('パソコンがなくても困りませんか？', '相談・下書き・要約はスマホで十分です。長い資料仕事が増えたらパソコンも併用してください。'), ('無料でどこまで使えますか？', '無料版で日常の相談は始められます。上限に当たる頻度が増えてから有料を検討してください。'), ('どのAIを選べばいいですか？', 'まず1つを公式アプリで試し、返信文と要約で相性を見てください。比べるのはその後で構いません。')]),
]
GUIDES += NEW10_1 + NEW10_2 + NEW10_3 + LONG_1 + LONG_2 + LONG_3 + FUKUGYO_1 + FUKUGYO_2 + FUKUGYO_3 + FUKUGYO_4 + FUKUGYO2_1 + FUKUGYO2_2 + FUKUGYO2_3 + FUKUGYO2_4 + KW_1 + KW_2 + KW_3 + KW2_1 + KW2_2 + KW2_3

PROOF_LINE = "運営者の実測：noteフォロワー48人でも、直近1ヶ月PV42,936・売上8,820円・購入13件（11月4件／12月9件）。この導線と型を、有料記事で手順まで公開しています。"

def cta_box(key, campaign, text):
    return f'<div class="cta-box"><p>{text}</p><span class="cta-proof">{PROOF_LINE}</span>{note_link(key,campaign)}</div>'

def proof_band(campaign, with_image=False):
    img = ""
    if with_image:
        img = ('<figure style="margin:0"><img src="/jisseki-ga4.jpg" alt="運営サイトのアクセス実績。12月のアクティブユーザー23,670、前月比+1165.78%、リアルタイム145" loading="lazy">'
               '<figcaption>運営サイトのアクセス実績（2026年12月19日時点）。12月のアクティブユーザー23,670、前月比+1165.78%。撮影時点のリアルタイムは145でした。</figcaption></figure>')
    body = f"""<section class="proof" aria-label="運営者の実績">
      <p class="proof-kicker">実績を先に公開します</p>
      <h2>フォロワー48人でも、検索から売れました。</h2>
      <p class="proof-lead">2026年9月7日にnoteを始め、11月に初売上。フォロワーを増やす前に、検索で困って来た読者が詰まった節の直後へ有料記事の導線を置く形に直した結果が、下の数字です。有料記事では、この導線の置き場所・無料部分の切り方・依頼文の型を、自分の記事にそのまま当てはめられる手順で公開しています。</p>
      <div class="proof-grid">
        <div class="proof-stat"><b>48人</b><span>noteフォロワー<br>少なくても購入は起きました</span></div>
        <div class="proof-stat"><b>42,936</b><span>直近1ヶ月のPV<br>入口は検索です</span></div>
        <div class="proof-stat"><b>8,820円</b><span>直近1ヶ月の売上<br>値下げではなく導線で作りました</span></div>
        <div class="proof-stat"><b>13件</b><span>購入件数<br>11月4件／12月9件と増えています</span></div>
      </div>"""
    if with_image:
        body += f"""<div class="proof-flex"><div>
        <ul>
          <li><strong>買うのはフォロワーではなく、困っている検索読者です。</strong>無料記事は詰まりの言葉で検索から来てもらい、詰まった節の直後に有料記事へつなぎます。</li>
          <li><strong>無料部分は判断材料まで、手順の本体は有料へ。</strong>全部説明すると買う理由が消えます。切り方の実例を有料記事に入れています。</li>
          <li><strong>価格は階段で決めます。</strong>入口¥500で最初の1本、本編¥980で仕組み化、全体像は実録¥9,800。値下げに頼らない並べ方です。</li>
        </ul>
        {note_link("jitsuroku", campaign)}
        <p style="margin-top:14px"><a href="/note-guide/">困りごと別に有料記事を選ぶ（有料記事ガイド）</a></p>
        </div>{img}</div>"""
    else:
        body += f"""<p style="margin-top:20px">この数字を作った導線の置き場所と無料部分の切り方は、実録の有料部分に手順まで入れています。まずは入口¥500から、自分の記事に当てはめてください。</p>
        {note_link("jitsuroku", campaign)}
        <p style="margin-top:14px"><a href="/note-guide/">困りごと別に有料記事を選ぶ（有料記事ガイド）</a></p>"""
    body += "</section>"
    return body

CLUSTERS = [
 ["privacy-line","privacy-company","confidential-line","learning-off","fake-app","checklist-submit"],
 ["prompt-template","prompt-copy-work","ask-quality","instructions-design","delegation-split","wall-bounce","compare-method"],
 ["reply-draft","summary-numbers","gijiroku","table-convert","excel-vlookup","excel-error","work-examples","office-efficiency","chatgpt-work-first"],
 ["smartphone-ai-start","smartphone-only","chatgpt-start-free","ai-what-can-do","gemini-howto","claude-howto","gemini-claude-doc","free-vs-paid","ai-3000yen"],
 ["ai-sidejob-start","sidejob-smartphone-jobs","sidejob-first-job","proposal-template","note-urenai","note-follower","note-free-part"],
 ["chatgpt-eikaiwa","ai-kondate","ai-mojiokoshi","ai-image-free","chatgpt-uso","ai-rirekisho","notebooklm-howto","ai-shikaku-study","ai-copyright","perplexity-howto"],
 ["ai-slide-free","ai-video-free","ai-eyecatch","chatgpt-instagram","ai-travel-plan","iphone-ai-howto","ai-shokumu-keireki","chatgpt-eigo-tensaku","ai-kondate-kids","pdf-ai-summary"],
 ["ai-sidejob-ayashii","ai-sidejob-1man","ai-sidejob-5man","ai-sidejob-osusume","ai-sidejob-portfolio","ai-sidejob-differentiation","ai-sidejob-free-tools","ai-sidejob-company","ai-sidejob-tax","ai-writing-tanka"],
 ["coconala-ai-start","crowdworks-ai","prompt-note-sale","ai-image-sell","line-stamp-ai","sns-daiko-ai","ai-video-sidejob","ai-blog-sidejob","ai-ebook-kindle","ai-youtube-sidejob"],
 ["ai-sidejob-shufu","ai-sidejob-ikuji","ai-sidejob-40dai50dai","ai-sidejob-student","ai-sidejob-senior","ai-sidejob-skillnashi","ai-sidejob-company-time","ai-sidejob-company","sidejob-smartphone-jobs"],
 ["ai-sidejob-tsuzukanai","ai-output-sonomama","ai-job-riyokahi","ai-sidejob-sagi-soudan","ai-sidejob-ayashii","sidejob-first-job","ai-sidejob-3man","ai-sidejob-10man","ai-sidejob-1man","ai-sidejob-5man"],
 ["chatgpt-login-ryokin","chatgpt-kaiyaku-rireki","chatgpt-onsei-kaiwa","chatgpt-kikensei","claude-code-howto","claude-ryokin-seigen","claude-project","claude-artifact","claude-gazou-dekinai","claude-kaiyaku-shogyo"],
 ["muse-howto-beginner","muse-free-ryokin","muse-chatgpt-chigai","muse-agent-jidouka","ai-compare-3","claude-howto","chatgpt-start-free","free-vs-paid"],
 ["note-nesage-kaidan","note-title-kata","note-urenai","note-follower","note-free-part","prompt-note-sale"],
 ["ai-shohin-setsumei","ai-youtube-script","ai-sns-toukou-10","ai-thumbnail-daiko","ai-banner-canva","ai-icon-coconala","line-stamp-urenai","ai-goods-zaikonashi","ai-narration-daiko","jimototenpo-sns"],
 ["ai-blog-affiliate","ai-article-ryosan","booth-ai-hyoji","notion-template-sale","excel-template-sale","lancers-ai","ai-blog-sidejob","coconala-ai-start","crowdworks-ai"],
]
def related_slugs(slug):
    for c in CLUSTERS:
        if slug in c:
            i=c.index(slug)
            return [c[(i+k)%len(c)] for k in (1,2,3)]
    return []

def guide_body(g):
    slug,title,desc,lead,sections,prompt,cta,faq = g
    extra_sections, extra_faq = EXTRA.get(slug, ([], []))
    all_sections = list(sections) + list(extra_sections)
    faq = list(faq) + list(extra_faq)
    toc_items = "".join(f'<li><a href="#s{i+1}">{h}</a></li>' for i,(h,b) in enumerate(all_sections))
    toc_items += '<li><a href="#prompt">コピペできる依頼文</a></li><li><a href="#faq">よくある質問</a></li>'
    parts=[h1_html(title),f'<p class="meta">最終確認日：{DATE}｜運営：オカピ研究所</p>',
           lead_html(lead),
           f'<nav class="toc"><strong>目次</strong><ol>{toc_items}</ol></nav>']
    for i,(h,b) in enumerate(all_sections):
        parts.append(f'<h2 id="s{i+1}">{h}</h2><p>{b}</p>')
        if i==0:
            parts.append(cta_box(cta, slug, "この型を副業・note販売に使うなら、手順の本体はnoteの有料記事にまとめています。まずは入口の1本からどうぞ。"))
    parts.append(f'<h2 id="prompt">コピペできる依頼文</h2><pre class="prompt">{html.escape(prompt)}</pre>')
    parts.append('<p>依頼文は<a href="/tools/prompt-maker/">依頼文メーカー</a>でも業務別に組み立てられます。送る前には<a href="/tools/before-send-check/">送る前チェック</a>で個人情報の混入を点検してください。</p>')
    parts.append('<h2 id="faq">よくある質問</h2>')
    for q,a in faq:
        parts.append(f"<details><summary>{q}</summary><p>{a}</p></details>")
    parts.append(note_free_section(slug))
    titles = {x[0]: x[1] for x in GUIDES}
    rel = "".join(card_html(r, titles[r]) for r in related_slugs(slug))
    parts.append(f"<h2>関連ガイド</h2><div class=\"cards\">{rel}</div>")
    parts.append(cta_box("muse", slug, "副業を単発で終わらせず、AI活用を仕組みとして回したい方は、末尾のこちらが本編です。"))
    parts.append(cta_box("jitsuroku", slug, "フォロワー48人で月PV42,936・売上8,820円を作った導線と価格の階段の全体像は、実録に全部入れています。noteやサイトで稼ぐ道を本気で作る方はこちらです。"))
    parts.append('<p><a href="/guides/">詰まり解決ガイド一覧へ戻る</a>／<a href="/note-guide/">有料記事ガイド</a></p>')
    return "".join(parts)

def cards_for(slugs):
    by = {g[0]: g for g in GUIDES}
    return "".join(card_html(by[x][0], by[x][1], by[x][2]) for x in slugs if x in by)

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    urls=[]
    cards="".join(card_html(g[0], g[1], g[2]) for g in GUIDES)
    urls.append(page("/","AI副業の始め方【初心者・スマホ】生成AIの使い方とnoteで稼ぐ手順",
      "AI副業を初心者・スマホで始める手順。生成AIの使い方、見本づくり、提案文、note有料記事の売り方まで、フォロワー48人で月PV42,936・売上8,820円の実測をもとに、コピペできる依頼文つきで解説します。",
      f"""{h1_html("AI副業、何から始めればいいですか？","スマホで最初の1件を取る順番を、実測つきで公開しています")}<p class="meta">最終確認日：{DATE}｜運営：オカピ研究所</p>
      {lead_html("「AIで稼ぎたいけど、何を売ればいいか分からない」——その状態から始めるためのサイトです。やることは2つだけです。見本を3本作って最初の1件を取るか、noteの無料記事から有料記事へ送る導線を作るか。道具への課金とフォロワー集めは後で構いません。収益は保証しませんが、フォロワー48人で売上8,820円を作った順番は全部公開しています。")}
      {now_choice([("まだ何も始めていない","最初の30日の順番はこちら","/fukugyo/"),("応募しても通らない・稼げない","直すのは応募数ではなく見本と提案文です","/guides/sidejob-first-job/"),("noteの有料記事が売れない","導線の置き場所と無料部分を直します","/guides/note-urenai/")])}
      {proof_band("top-proof", with_image=True)}
      <div class="hero-visual" aria-hidden="true"><div class="hv-main"><small>AI side job roadmap</small><strong>見本3本と提案文で、<br>最初の1件を取りにいく。</strong><span>スマホ・無料版から始めるAI副業の順番を、実測つきで公開しています</span></div><div class="hv-side"><small>note monetization</small><strong>フォロワー48人でも<br>検索から売れました</strong><span>導線の置き場所と無料部分の切り方が本体です</span></div></div>
      <h2>AI副業は、この順番で始めてください</h2>
      <p>分野を1つ決める→見本を3本作る→提案文で相手の困りごとに答える→納品前の確認で2件目につなげる。この順番を外すと、情報収集と道具への課金だけで終わります。全体像は<a href="/fukugyo/">AI副業ロードマップ</a>にまとめています。</p>
      <div class="cards">{cards_for(["ai-sidejob-start","sidejob-smartphone-jobs","sidejob-first-job","proposal-template","smartphone-ai-start","prompt-copy-work"])}</div>
      <h2>noteで売るなら、導線と無料部分を直してください</h2>
      <p>買うのはフォロワーではなく、検索で困って来た読者です。無料記事の詰まった節の直後に有料記事へのリンクを置き、無料部分では判断材料まで、手順の本体は有料範囲に置く。これが実測で購入につながった形です。</p>
      <div class="cards">{cards_for(["note-follower","note-urenai","note-free-part","ai-eyecatch","chatgpt-instagram","ai-copyright"])}</div>
      <h2>副業の作業を速くする道具（無料・登録不要）</h2><div class="cards">
      <div class="card"><a href="/tools/prompt-maker/">依頼文メーカー</a><p>業務と相手・目的を選ぶと、コピペ用プロンプトが組み上がります。</p></div>
      <div class="card"><a href="/tools/before-send-check/">送る前チェック</a><p>貼った文章に個人情報らしきものがないか、ブラウザ内だけで判定します。サーバーには送りません。</p></div></div>
      <h2>副業で詰まったときのガイド全{len(GUIDES)}本</h2><p>返信文・要約・Excel・個人情報の線引きなど、受注後の作業で詰まる場所を業務別にまとめています。稼ぐための型は、作業の型が安定してから積み上がります。</p><div class="cards">{cards}</div>
      <h2>副業に使うAIの選び方</h2><p><a href="/hajimekata/">はじめ方</a>／<a href="/hikaku/">ChatGPT・Gemini・Claude比較</a>／<a href="/ryokin/">料金の選び方（無料で十分か、有料にする境目）</a></p>
      <h2>noteの無料記事（フォローで新着を受け取れます）</h2>
      <p>このサイトのガイドと同じ型を、noteの無料記事でも公開しています。まずは詰まっているテーマからどうぞ。</p>
      <ul>
      <li>{free_note_link("n6990f6719744","フォロワー48人でも有料記事は売れました","top")}</li>
      <li>{free_note_link("n0067b78884d5","家族の相談をAIにするとき、名前を「Aさん」に変えるだけでは足りません","top")}</li>
      <li>{free_note_link("ncbe95db589e5","「VLOOKUPが合わない」をAIに聞くとき、式だけ貼ると外れます","top")}</li>
      <li>{free_note_link("nadd63073f39b","AI副業、何から始める？未経験の最初の30日","top")}</li>
      <li>{free_note_link("n52139db80b37","AIの「もっともらしい嘘」を見抜く裏取りの手順","top")}</li>
      </ul>
      <p>無料記事の一覧は{note_link("magazine","top")}にまとまっています。</p>
      {cta_box("onegai","top","無料ガイドで解決の入口を掴んだら、型の本体はnoteの入口記事にあります。")}
      {cta_box("muse","top","仕組みとして回したい方はこちらが本編です。")}""",
      faq=[("AI副業は何から始めればいいですか？","分野を1つ決め、見本を3本作り、提案文で相手の困りごとに答える順番です。道具への課金は、稼げてからで構いません。"),
           ("スマホだけでAI副業はできますか？","文章の下書き・要約・提案文づくりはスマホで始められます。大量の表仕事や細かい画像確認が増えたらパソコンも併用してください。"),
           ("AI副業でどれくらい稼げますか？","保証はできません。当サイト運営者の実測はフォロワー48人・直近1ヶ月PV42,936・売上8,820円・購入13件です。見本と導線の質で大きく変わります。")]))
    urls.append(page("/fukugyo/","AI副業ロードマップ｜最初の1件とnote販売までの順番【初心者・スマホ】",
      "AI副業を初心者・スマホで始めるロードマップ。分野選び、見本3本、提案文、納品前の確認、note有料記事の導線までを順番に解説。実測数字つき。",
      f"""{h1_html("最初の1件まで、迷わず進む順番","分野選びから見本3本、提案文、note販売まで")}<p class="meta">最終確認日：{DATE}｜運営：オカピ研究所</p>
      {lead_html("情報収集で終わる人が一番多い場所です。順番は「分野を1つ決める→見本3本→提案文→納品前の確認」で固定してください。noteで売る場合は、詰まりの言葉で無料記事を書き、詰まった節の直後に有料記事への導線を置きます。課金とフォロワー集めは、この順番の後で構いません。収益を保証するものではありません。")}
      {now_choice([("何を売るか決まっていない","ジャンルの選び方から","/guides/ai-sidejob-osusume/"),("スマホだけで始めたい","できる仕事とできない仕事の線引き","/guides/sidejob-smartphone-jobs/"),("noteで売りたい","フォロワーが少なくても売れる導線","/guides/note-follower/")])}
      {proof_band("fukugyo-proof", with_image=True)}
      <h2>最初の30日は、この順番で固定してください</h2>
      <div class="table-wrap"><table><tr><th>時期</th><th>やること</th><th>終わりの目安</th></tr>
      <tr><td>1週目</td><td>分野を1つ決め、無料版のAIを公式アプリで始める</td><td>狙う仕事が1つに絞れている</td></tr>
      <tr><td>2週目</td><td>応募先に近い題材で見本を3本作る</td><td>すぐ読める見本が3本ある</td></tr>
      <tr><td>3週目</td><td>提案文を「相手の困りごと」から書く形にする</td><td>案件ごとに冒頭を書き換えられる</td></tr>
      <tr><td>4週目</td><td>応募し、返信の有無で見本・提案文・応募先を切り分ける</td><td>直す場所が1つ決まっている</td></tr></table></div>
      <div class="cards">{cards_for(["ai-sidejob-start","sidejob-smartphone-jobs","sidejob-first-job","proposal-template"])}</div>
      <h2>noteで売る道は、検索と導線で作ってください</h2>
      <p>有料記事を置いただけでは売れません。無料記事は読者の詰まりの言葉で検索から来てもらい、詰まった節の直後に有料記事へのリンクを置きます。無料部分では判断材料を渡し、手順の本体・数字の表・テンプレートは有料範囲に置いてください。価格は入口・本編・全体像の階段にすると、値下げに頼らずに済みます。</p>
      <div class="cards">{cards_for(["note-follower","note-urenai","note-free-part"])}</div>
      {cta_box("onegai","fukugyo","提案文と依頼文の型10選は、noteの入口記事にまとめています。見本づくりの前に型を持ってください。")}
      <h2>受注後に詰まる場所を先に潰してください</h2>
      <p>最初の1件の後は、返信文・要約・表の整理・個人情報の線引きで詰まります。クライアントの名前や未公開の数字は、そのままAIに入れないでください。納品前には固有名詞・数字・リンクを1つずつ確認します。この確認こそが、2件目につながる差になります。</p>
      <div class="cards">{cards_for(["reply-draft","summary-numbers","privacy-line","checklist-submit","prompt-template","delegation-split"])}</div>
      <h2>よくある質問</h2>
      <details><summary>スマホだけでAI副業はできますか？</summary><p>文章の下書き・要約・提案文づくりはスマホで始められます。大量の表仕事や細かい画像確認が増えたらパソコンも併用してください。</p></details>
      <details><summary>最初に有料プランへ課金すべきですか？</summary><p>まず無料版で見本を作ってください。上限に当たる頻度が増えてから課金する順番が安全です。</p></details>
      <details><summary>どれくらい稼げますか？</summary><p>保証はできません。当サイト運営者の実測はフォロワー48人・直近1ヶ月PV42,936・売上8,820円・購入13件です。見本・提案文・導線の質で大きく変わります。</p></details>
      {cta_box("muse","fukugyo","副業を仕組みとして回し、サイトや記事づくりまで任せたい方は、こちらが本編です。")}""",
      faq=[("AI副業は何から始めればいいですか？","分野を1つ決め、見本を3本作り、提案文で相手の困りごとに答える順番です。"),
           ("スマホだけでAI副業はできますか？","文章系の仕事はスマホで始められます。確認の細かさが増えたらパソコンも併用してください。"),
           ("AI副業でどれくらい稼げますか？","保証はできません。実測の一例として、フォロワー48人・直近1ヶ月PV42,936・売上8,820円・購入13件を公開しています。")]))
    urls.append(page("/hajimekata/","AI副業のはじめ方｜初心者はこの順番で",
      "AI副業をスマホで始める順番。無料で見本を作る、型を作る、最初の1件を取る、上限に当たったら有料を検討する階段。",
      f"""<h1>AI副業のはじめ方</h1><p class="meta">最終確認日：{DATE}</p>
      <p class="lead">答え：順番は「無料で見本を3本作る→提案文の型を作る→最初の1件を取る→上限に当たるようになったら有料を検討」です。最初から課金する必要はありません。全体像は<a href="/fukugyo/">AI副業ロードマップ</a>にまとめています。</p>
      <h2>階段表</h2><div class="table-wrap"><table><tr><th>段階</th><th>やること</th><th>目安</th></tr>
      <tr><td>1</td><td>無料版で、返信文か要約を1つ任せる</td><td>今日</td></tr>
      <tr><td>2</td><td>うまくいった依頼文を型にして保存する</td><td>1週間</td></tr>
      <tr><td>3</td><td>業務別の詰まりガイドで型を増やす</td><td>1か月</td></tr>
      <tr><td>4</td><td>無料版の上限に週に何度も当たるなら有料を検討</td><td>そのとき</td></tr></table></div>
      {cta_box("onegai","hajimekata","型の作り方の本体は、noteの入口記事にまとめています。")}
      <h2>次に読む</h2><p><a href="/hikaku/">AI比較</a>／<a href="/guides/">詰まり解決ガイド</a>／<a href="/tools/prompt-maker/">依頼文メーカー</a></p>
      {cta_box("muse","hajimekata","仕組みとして回す段階の本編はこちらです。")}
      {cta_box("jitsuroku","hajimekata","フォロワー48人で月PV42,936・売上8,820円を作った導線と価格の階段の全体像は、実録に全部入れています。")}""",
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
      {cta_box("muse","hikaku","AIを仕組みとして回す本編はこちらです。")}
      {cta_box("jitsuroku","hikaku","フォロワー48人で月PV42,936・売上8,820円を作った導線と価格の階段の全体像は、実録に全部入れています。")}""",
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
      {cta_box("muse","ryokin","AI活用を仕組みにする本編はこちらです。")}
      {cta_box("jitsuroku","ryokin","フォロワー48人で月PV42,936・売上8,820円を作った導線と価格の階段の全体像は、実録に全部入れています。")}""",
      faq=[("一番安い有料プランはどれですか？","時期で変わります。上の目安表と公式料金ページで、その時点の金額を確認してください。"),
           ("年払いは得ですか？","続ける確信が持ててからで構いません。まず月払いで1か月試してください。")]))
    urls.append(page("/guides/","AI副業の詰まり解決ガイド一覧｜受注・note販売・作業の型",
      "AI副業で詰まる場所のガイド一覧。見本・提案文・note販売・返信文・要約・個人情報の線引きまで、コピペできる依頼文つき。",
      f"""{h1_html("今、どこで詰まっていますか？",f"詰まり解決ガイド全{len(GUIDES)}本。近いものから1本だけ読んでください")}<p class="meta">最終確認日：{DATE}</p>
      {lead_html("全部読む必要はありません。今いちばん困っている場所のガイドを1本だけ開いてください。各ガイドに、コピペできる依頼文とFAQが入っています。")}
      {now_choice([("稼げない・最初の1件が取れない","見本と提案文の直し方","/guides/sidejob-first-job/"),("noteが売れない","導線・価格・無料部分の直し方","/guides/note-urenai/"),("AIの答えが外れる","頼み方と材料の渡し方","/guides/ask-quality/"),("個人情報を入れていいか不安","送る前の線引き","/guides/privacy-line/")])}
      <h2>ガイド全{len(GUIDES)}本</h2>
      <div class="cards">{cards}</div>
      {cta_box("onegai","guides-index","型の本体はnoteの入口記事にあります。")}
      {cta_box("muse","guides-index","AI活用を仕組みとして回す本編はこちらです。")}
      {cta_box("jitsuroku","guides-index","フォロワー48人で月PV42,936・売上8,820円を作った導線と価格の階段の全体像は、実録に全部入れています。")}"""))
    for g in GUIDES:
        urls.append(page(f"/guides/{g[0]}/", g[1], g[2], guide_body(g), faq=list(g[7]) + list(EXTRA.get(g[0], ([], []))[1]), og_slug=g[0]))
    # tools
    urls.append(page("/tools/","無料道具一覧｜依頼文メーカーと送る前チェック",
      "AI副業の作業を速くする無料道具の一覧。依頼文メーカーと送る前チェックは登録不要で、入力内容はサーバーに送りません。",
      f"""<h1>無料道具一覧</h1><p class="meta">無料・登録不要｜最終確認日：{DATE}</p>
      <p class="lead">答え：依頼文を作るなら依頼文メーカー、AIに貼る前の点検なら送る前チェックです。どちらもブラウザ内だけで動きます。</p>
      <div class="cards">
      <div class="card"><a href="/tools/prompt-maker/">依頼文メーカー</a><p>業務と相手・目的を選ぶと、コピペ用プロンプトが組み上がります。</p></div>
      <div class="card"><a href="/tools/before-send-check/">送る前チェック</a><p>貼った文章に個人情報らしきものがないか、ブラウザ内だけで判定します。サーバーには送りません。</p></div></div>
      <h2>道具の次は、型を増やしてください</h2>
      <p>道具で作った依頼文は、うまくいったら保存して型にしてください。業務別の型は<a href="/guides/">詰まり解決ガイド</a>に、副業全体の順番は<a href="/fukugyo/">AI副業ロードマップ</a>にまとめています。</p>
      {cta_box("onegai","tools-index","業務別の型10選の本体は、noteの入口記事にあります。")}
      {cta_box("muse","tools-index","AI活用を仕組みとして回す本編はこちらです。")}
      {cta_box("jitsuroku","tools-index","フォロワー48人で月PV42,936・売上8,820円を作った導線と価格の階段の全体像は、実録に全部入れています。")}""",
      faq=[("道具の利用に登録は必要ですか？","不要です。入力内容はサーバーに送らず、ブラウザ内だけで処理します。")]))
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
      {cta_box("muse","tool-prompt-maker","仕組みとして回す本編はこちらです。")}
      {cta_box("jitsuroku","tool-prompt-maker","フォロワー48人で月PV42,936・売上8,820円を作った導線と価格の階段の全体像は、実録に全部入れています。")}""",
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
      {cta_box("muse","tool-before-send","仕組みとして回す本編はこちらです。")}
      {cta_box("jitsuroku","tool-before-send","フォロワー48人で月PV42,936・売上8,820円を作った導線と価格の階段の全体像は、実録に全部入れています。")}""",
      faq=[("文章は外部に送られますか？","送られません。判定はブラウザ内だけで行います。"),
           ("これで安全と言えますか？","言えません。機械判定は補助です。名前や条件の組み合わせは自分の目で確認してください。")]))
    urls.append(page("/updates/","今週のAI変更点｜新機能・料金変更の速報ハブ",
      "ChatGPT・Gemini・Claudeの新機能・料金変更・無料枠変更を、公式発表で裏取りして週1回まとめるハブ。",
      f"""<h1>今週のAI変更点</h1><p class="meta">最終確認日：{DATE}｜週1回、公式発表がある週だけ更新します</p>
      <p class="lead">答え：変更点は公式発表で裏取りできたものだけを載せます。噂やリークは載せません。</p>
      <h2>2026年12月19日時点</h2>
      <p>このハブは開設直後です。料金の目安は<a href="/ryokin/">料金の選び方</a>に確認日つきでまとめています。次回更新で、公式発表のあった変更点をここに集約します。</p>
      {cta_box("onegai","updates","型の本体はnoteの入口記事にあります。")}
      {cta_box("muse","updates","変更に振り回されず仕組みで回す本編はこちらです。")}
      {cta_box("jitsuroku","updates","フォロワー48人で月PV42,936・売上8,820円を作った導線と価格の階段の全体像は、実録に全部入れています。")}"""))
    urls.append(page("/note-guide/","有料記事ガイド｜AI副業・note販売でどれを買えばいいか",
      "note有料記事の階段ガイド。入口¥500×2からMuse活用完全ガイド¥980、実録¥9,800までの選び方。",
      f"""{h1_html("有料記事、どれを買えばいいですか？","困りごとが1つなら入口¥500から。全部買う必要はありません")}<p class="meta">最終確認日：{DATE}</p>
      {lead_html("迷ったら、今いちばん詰まっている困りごとの入口¥500を1本だけ選んでください。AI活用を仕組みにしたい段階なら¥980、サイト運営の全体像が欲しいなら実録¥9,800です。無料ガイドは判断材料、有料記事はそのまま当てはめる手順と型です。")}
      {proof_band("note-guide-proof", with_image=True)}
      <h2>困りごと別に選んでください</h2>
      <div class="table-wrap"><table><tr><th>困りごと</th><th>記事と、買うと手に入るもの</th></tr>
      <tr><td>個人情報を入れていいか分からない</td><td>{note_link("privacy","note-guide")}<span class="value-note">入れていい情報・ダメな情報の線引きを、送る前に自分で判定できる形で持ち帰れます。無料ガイドの「組み合わせで特定される」話の先、実務の判定手順が本体です。</span></td></tr>
      <tr><td>依頼文が毎回外れる・型が欲しい</td><td>{note_link("onegai","note-guide")}<span class="value-note">業務別のお願い文10選を、空欄を埋めるだけで使える形で持ち帰れます。毎回ゼロから考える時間を、型のコピーに置き換えるための1本です。</span></td></tr>
      <tr><td>AI活用を仕組みとして回したい</td><td>{note_link("muse","note-guide")}<span class="value-note">単発の相談から、調査・作成・確認まで任せる仕組みへの移し方が本体です。サイト・記事・道具づくりを実際に回している運営の手順をまとめています。</span></td></tr>
      <tr><td>専門サイト構築・運営の全体像が欲しい</td><td>{note_link("jitsuroku","note-guide")}<span class="value-note">フォロワー48人・直近1ヶ月PV42,936・売上8,820円を作った導線、無料部分の切り方、価格の階段まで、数字の裏側を全部公開しています。自分のnote・サイトに当てはめるための全体像です。</span></td></tr></table></div>
      <h2>迷ったら入口¥500から</h2>
      <p>最初から全部買う必要はありません。今いちばん詰まっている困りごとの入口1本を買い、自分の仕事・記事に当てはめてください。型が1つ回り始めると、次の困りごとも同じ手順で解けるようになります。</p>
      <p>無料記事は{note_link("magazine","note-guide")}にまとまっています。メンバーシップの案内もnote側にあります。</p>""",
      faq=[("入口の2本はどちらからですか？","個人情報が不安ならプライバシー、依頼文が外れるならお願い文からどうぞ。")]))
    urls.append(page("/about/","運営について｜AI活用ナビ",
      "AI活用ナビの運営情報。オカピ研究所が、スマホでAIを使う人の詰まり解決ガイドと道具を公開しています。",
      f"""<h1>運営について</h1><p class="meta">最終確認日：{DATE}</p>
      <p>AI活用ナビは、オカピ研究所が運営する、AIで稼ごう・副業しようとしている人のためのガイドと道具のサイトです。見本づくり、提案文、note有料記事の導線、受注後の作業の型を、実測数字と一緒に公開しています。</p>
      <p>方針：答えを先頭に置く、コピペできる依頼文を添える、料金・機能は確認日と出典を明記する。</p>
      {proof_band("about-proof", with_image=True)}
      <p>無料記事と有料記事は{note_link("magazine","about")}にあります。</p>
      {cta_box("onegai","about","型の本体はnoteの入口記事にあります。まずは入口の1本からどうぞ。")}
      {cta_box("muse","about","AI活用を仕組みとして回す本編はこちらです。")}"""))
    # sitemap / robots / feed
    sm = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls: sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>2026-12-19</lastmod></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT,"sitemap.xml"),"w").write("\n".join(sm))
    open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    items="".join(f"<item><title>{html.escape(g[1])}</title><link>{BASE}/guides/{g[0]}/</link><guid>{BASE}/guides/{g[0]}/</guid><description>{html.escape(g[2])}</description></item>" for g in GUIDES)
    open(os.path.join(OUT,"feed.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>AI活用ナビ</title><link>{BASE}/</link><description>AI副業の詰まり解決ガイド</description>{items}</channel></rss>')
    # icons / verification files (assets/ -> site root)
    assets_dir = os.path.join(os.path.dirname(__file__), "assets")
    for name in ("favicon.ico","favicon-32x32.png","favicon-16x16.png","apple-touch-icon.png","icon-512.png","googlee07fe73b9f8e1428.html","jisseki-ga4.jpg"):
        src = os.path.join(assets_dir, name)
        if os.path.exists(src): shutil.copyfile(src, os.path.join(OUT, name))
    print(len(urls),"pages")
    for u in urls: print(u)

if __name__=="__main__": build()
