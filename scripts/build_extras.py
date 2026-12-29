#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extra pages for family-ai-blackout-qa: scenario (text adventure), daily challenge, badges.
Run after build.py:  python3 scripts/build.py && python3 scripts/build_extras.py
"""
import html
import json
import pathlib

import build as B

OUT = B.OUT
LANGS = B.LANGS

# ---------------------------------------------------------------- scenario ①
# node: {t: text, c: [[choice_text, next_id], ...]} ; ending nodes: {end: key, title, t}
SCEN = {
    "ko": {
        "title": "정전 첫 5분 — 시나리오",
        "intro": "정전이 시작된 순간부터 첫 5분. 선택에 따라 엔딩이 갈린다.",
        "restart": "처음부터",
        "found": "발견한 엔딩 {n}/3",
        "back": "← 퀴즈로",
        "nodes": {
            "start": {"t": "15:02. 형광등이 두 번 깜빡이고 꺼진다. 이웃집도 어두워졌다. 휴대폰 배터리 43%. 가장 먼저 무엇을 하는가?",
                      "c": [["냉장고를 열어 안을 확인한다", "fridge"],
                            ["손전등을 찾으러 간다", "light"],
                            ["승강기를 타고 밖을 확인한다", "elevator"],
                            ["가족 단톡방에 '정전?' 문자를 보낸다", "chat"]]},
            "fridge": {"t": "냉장고 문을 열자 찬 공기가 빠져나간다. 내용물이 잘 보이지도 않는다. 서둘러 문을 닫는다.",
                       "c": [["손전등을 찾으러 간다", "light"], ["승강기로 내려간다", "elevator"]]},
            "elevator": {"end": "elevator", "title": "🛗 갇힘 엔딩",
                         "t": "승강기 문이 닫히고 잠시 후 멈춘다. 내부 조명도 꺼졌다. 정전 중 승강기는 함정이다. 계단만 이용한다."},
            "chat": {"t": "단톡방에 '여기도 나갔다'는 답이 온다. 폰 배터리가 41%로 줄었다.",
                     "c": [["손전등을 찾는다", "light"], ["뉴스를 검색한다", "search"]]},
            "search": {"t": "데이터가 터지지 않는다. 배터리만 38%로 줄었다. 소식은 라디오가 준다.",
                       "c": [["수동충전 라디오를 켠다", "radio"]]},
            "light": {"t": "거실 서랍에서 손전등과 여분 건전지를 찾았다. WiFi도 꺼졌다. 다음은?",
                      "c": [["수동충전 라디오를 켠다", "radio"], ["TV를 켜본다", "tv"], ["촛불을 찾는다", "candle"]]},
            "tv": {"t": "TV는 당연히 켜지지 않는다. 2분이 그냥 지났다.",
                   "c": [["라디오를 켠다", "radio"]]},
            "candle": {"t": "촛불은 불이 옮기기 쉽고, 아이 손이 닿으면 위험하다. 지침서는 LED 랜턴을 쓴다.",
                       "c": [["랜턴을 켜고 라디오를 켠다", "radio"]]},
            "radio": {"t": "KBS 1라디오(서울 FM 97.3 / AM 711)에서 소식. '계통 점검, 복구 예상 3~4시간.' 이제?",
                      "c": [["폰을 파워뱅크에 연결하고 절전 모드", "phone"], ["가족에게 계속 전화한다", "call"], ["물 2L를 정해 둔 자리에 둔다", "water"]]},
            "call": {"t": "전화는 연결되지 않고 배터리만 33%로 줄었다. 문자 3통이 더 빠르다.",
                     "c": [["파워뱅크를 연결한다", "phone"]]},
            "phone": {"t": "파워뱅크에 연결. 가족에게 '집에서 대기' 문자 3통. 냉장고는 닫힌 채다. 이제?",
                      "c": [["물·손전등 위치를 다시 확인한다", "water"], ["밖으로 나가 상황을 본다", "risky"]]},
            "water": {"t": "물·손전등·라디오·파워뱅크가 모두 제자리에 있다. 가족이 돌아오면 그대로 설명할 수 있다.",
                      "c": [["지침서 09절 준비 점검을 해본다", "end_ready"], ["불 끄고 조용히 기다린다", "end_ready"]]},
            "risky": {"end": "risky", "title": "🚶 위험 엔딩",
                      "t": "밖으로 나가 순찰에 빈틈이 생겼다. 정전 때는 집에서 버틴다 — 라디오로 소식을 듣고 8시간 안에 움직인다."},
            "end_ready": {"end": "ready", "title": "🕯 만전 엔딩",
                          "t": "정전의 첫 5분을 지침서대로 보냈다. 가족에게 그대로 설명할 수 있다."},
        },
    },
    "en": {
        "title": "First 5 minutes of an outage — scenario",
        "intro": "The first five minutes after the lights go out. Your choices decide the ending.",
        "restart": "Start over",
        "found": "Endings found {n}/3",
        "back": "← Back to quiz",
        "nodes": {
            "start": {"t": "15:02. The ceiling lights flicker twice and die. The neighbours are dark too. Phone at 43%. What do you do first?",
                      "c": [["Open the fridge to see what is inside", "fridge"],
                            ["Go and find the flashlight", "light"],
                            ["Take the elevator to check outside", "elevator"],
                            ["Text the family group chat: 'Outage?'", "chat"]]},
            "fridge": {"t": "Cold air spills out of the fridge. You can barely see inside. You close it quickly.",
                       "c": [["Go and find the flashlight", "light"], ["Take the elevator down", "elevator"]]},
            "elevator": {"end": "elevator", "title": "🛗 Trapped ending",
                         "t": "The doors close, then the car stops. The lights inside are gone. During an outage the elevator is a trap — use the stairs."},
            "chat": {"t": "The group chat replies 'ours is out too'. Your phone drops to 41%.",
                     "c": [["Find the flashlight", "light"], ["Search the news", "search"]]},
            "search": {"t": "No data, no page load. The battery drops to 38%. News comes from the radio.",
                       "c": [["Turn on the hand-crank radio", "radio"]]},
            "light": {"t": "Living-room drawer: the flashlight and spare batteries. Wi-Fi is gone too. Next?",
                      "c": [["Turn on the hand-crank radio", "radio"], ["Try the TV", "tv"], ["Look for candles", "candle"]]},
            "tv": {"t": "Of course the TV stays dark. Two minutes gone.",
                   "c": [["Turn on the radio", "radio"]]},
            "candle": {"t": "Candles tip over easily and children reach them. The playbook uses LED lanterns.",
                       "c": [["Switch on the lantern and the radio", "radio"]]},
            "radio": {"t": "On the radio (NOAA Weather Radio 162.4–162.55 MHz in the US / BBC Radio 4 LW 198 kHz in the UK): 'Grid inspection, expected restoration 3–4 hours.' Now?",
                      "c": [["Plug the phone into the power bank, save power", "phone"], ["Keep calling the family", "call"], ["Set out the 2 L water reserve", "water"]]},
            "call": {"t": "No answer, and the battery drops to 33%. Three texts travel further than a call.",
                     "c": [["Connect the power bank", "phone"]]},
            "phone": {"t": "Power bank connected. Three texts sent: 'stay home, wait'. The fridge stays closed. Now?",
                      "c": [["Re-check water and flashlight positions", "water"], ["Go outside to see what is happening", "risky"]]},
            "water": {"t": "Water, flashlight, radio and power bank are where they belong. You could explain it to the family as is.",
                      "c": [["Run the playbook section 09 readiness check", "end_ready"], ["Turn off the light and wait quietly", "end_ready"]]},
            "risky": {"end": "risky", "title": "🚶 Risky ending",
                      "t": "Going outside leaves the house unwatched. During an outage you hold the house — listen to the radio and move within eight hours."},
            "end_ready": {"end": "ready", "title": "🕯 Full-mastery ending",
                          "t": "You spent the first five minutes of the outage exactly as the playbook says. You can explain it to your family."},
        },
    },
    "zh": {
        "title": "停电后的前5分钟 — 情景测验",
        "intro": "从灯灭的那一刻起的五分钟。不同的选择通向不同的结局。",
        "restart": "重新开始",
        "found": "已发现结局 {n}/3",
        "back": "← 返回测验",
        "nodes": {
            "start": {"t": "15:02。日光灯闪了两下就灭了。邻居家也黑了。手机电量 43%。你最先做什么？",
                      "c": [["打开冰箱看看里面", "fridge"],
                            ["去找手电筒", "light"],
                            ["坐电梯下楼看看情况", "elevator"],
                            ["在家人群里发『停电了？』", "chat"]]},
            "fridge": {"t": "冰箱门一开，冷气跑出来，里面几乎看不清。赶紧把门关上。",
                       "c": [["去找手电筒", "light"], ["坐电梯下楼", "elevator"]]},
            "elevator": {"end": "elevator", "title": "🛗 被困结局",
                         "t": "电梯门关上没多久就停住了，灯也灭了。停电时电梯是陷阱——只能走楼梯。"},
            "chat": {"t": "群里回『我们这也停了』。你的手机电量降到 41%。",
                     "c": [["找手电筒", "light"], ["上网搜新闻", "search"]]},
            "search": {"t": "没有数据，网页打不开，电量只剩 38%。消息要靠收音机。",
                       "c": [["打开手摇收音机", "radio"]]},
            "light": {"t": "客厅抽屉里找到手电筒和备用电池。WiFi 也断了。下一步？",
                      "c": [["打开手摇收音机", "radio"], ["试试电视", "tv"], ["找蜡烛", "candle"]]},
            "tv": {"t": "电视当然开不了。两分钟白白过去。",
                   "c": [["打开收音机", "radio"]]},
            "candle": {"t": "蜡烛容易倒，孩子一碰就危险。指南里用 LED 灯。",
                       "c": [["打开灯和收音机", "radio"]]},
            "radio": {"t": "收音机里传来消息（中国之声，北京 FM 106.1 / AM 639）：『线路检修，预计3~4小时恢复。』现在？",
                      "c": [["把手机接上充电宝并省电", "phone"], ["一直给家人打电话", "call"], ["把 2 升水放到固定位置", "water"]]},
            "call": {"t": "电话打不通，电量只剩 33%。三条短信比电话更容易送到。",
                     "c": [["接上充电宝", "phone"]]},
            "phone": {"t": "已接上充电宝。给家人发了三条『在家等着』。冰箱一直关着。现在？",
                      "c": [["再确认水和手电筒的位置", "water"], ["出门看看情况", "risky"]]},
            "water": {"t": "水、手电、收音机、充电宝都在原位。家人回来你能原样讲清楚。",
                      "c": [["做一遍指南第09节准备自检", "end_ready"], ["关灯安静等待", "end_ready"]]},
            "risky": {"end": "risky", "title": "🚶 危险结局",
                      "t": "出门让家里留下了空档。停电时守在家里——听收音机，8 小时内再行动。"},
            "end_ready": {"end": "ready", "title": "🕯 满分结局",
                          "t": "停电的头五分钟你完全按指南做了。家人回来你能讲给他们听。"},
        },
    },
    "ja": {
        "title": "停電の最初の5分 — シナリオ",
        "intro": "明かりが消えた瞬間からの5分間。選択で結末が変わる。",
        "restart": "最初から",
        "found": "見つけた結末 {n}/3",
        "back": "← クイズへ",
        "nodes": {
            "start": {"t": "15:02。蛍光灯が2回まばたいて消える。隣の家も暗い。スマホは43%。最初に何をする？",
                      "c": [["冷蔵庫を開けて中を見る", "fridge"],
                            ["懐中電灯を探しに行く", "light"],
                            ["エレベーターで外を見に行く", "elevator"],
                            ["家族LINEに『停電？』と送る", "chat"]]},
            "fridge": {"t": "冷蔵庫を開けると冷気が抜けていき、中もよく見えない。急いで閉める。",
                       "c": [["懐中電灯を探しに行く", "light"], ["エレベーターで下りる", "elevator"]]},
            "elevator": {"end": "elevator", "title": "🛗 閉じ込め結末",
                         "t": "ドアが閉まり、しばらくして止まった。かご内の明かりも消えている。停電中のエレベーターは罠——階段だけを使う。"},
            "chat": {"t": "グループに『こちらも停電』と返信が来た。スマホは41%に減った。",
                     "c": [["懐中電灯を探す", "light"], ["ニュースを検索する", "search"]]},
            "search": {"t": "データがつながらない。電池だけ38%に減った。情報はラジオがくれる。",
                       "c": [["手回しラジオをつける", "radio"]]},
            "light": {"t": "リビングの引き出しに懐中電灯と予備電池。WiFiも切れた。次は？",
                      "c": [["手回しラジオをつける", "radio"], ["テレビをつけてみる", "tv"], ["ろうそくを探す", "candle"]]},
            "tv": {"t": "テレビがつくはずもない。2分が消えた。",
                   "c": [["ラジオをつける", "radio"]]},
            "candle": {"t": "ろうそくは倒れやすく、子どもの手が届く。指針はLEDランタンを使う。",
                       "c": [["ランタンをつけてラジオをつける", "radio"]]},
            "radio": {"t": "ラジオ（NHKラジオ第1 東京 AM594kHz）から『系統点検、復旧は3〜4時間の見込み』。次は？",
                      "c": [["スマホをモバイルバッテリーにつなぎ省電力に", "phone"], ["家族に電話をかけ続ける", "call"], ["水2Lを決めた場所に置く", "water"]]},
            "call": {"t": "電話はつながらず、電池だけ33%に減った。SMS3通のほうが届く。",
                     "c": [["モバイルバッテリーをつなぐ", "phone"]]},
            "phone": {"t": "バッテリー接続。家族に『家で待機』を3通。冷蔵庫は閉めたままだ。次は？",
                      "c": [["水と懐中電灯の場所を確認する", "water"], ["外に出て状況を見る", "risky"]]},
            "water": {"t": "水・懐中電灯・ラジオ・バッテリーが定位置にある。家族が帰ったらそのまま説明できる。",
                      "c": [["指針09節の準備点検をする", "end_ready"], ["明かりを消して静かに待つ", "end_ready"]]},
            "risky": {"end": "risky", "title": "🚶 危険結末",
                      "t": "外に出たせいで家に隙ができた。停電のときは家で持ちこたえる——ラジオで聞き、8時間以内に動く。"},
            "end_ready": {"end": "ready", "title": "🕯 満点結末",
                          "t": "停電最初の5分を指針どおりに過ごした。家族にそのまま説明できる。"},
        },
    },
}

SCEN_T = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root{{--paper:#f7f4ec;--paper2:#efeadd;--ink:#17160f;--ink2:#403d33;--ink3:#6c675a;--rule:#d9d2bf;--accent:#b23a12;--accent2:#1f5a4a;--card:#fbf9f2;--ok:#1f5a4a;--bad:#a02a1f}}
html[data-theme=dark]{{--paper:#16150f;--paper2:#22201a;--ink:#f0ecdf;--ink2:#cfc9b8;--ink3:#a09a86;--rule:#3b372c;--accent:#e0703c;--accent2:#7fb8a4;--card:#1c1a14;--ok:#7fb8a4;--bad:#e0703c}}
body{{margin:0;background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic","Hiragino Sans",sans-serif;font-size:16px;line-height:1.65;word-break:keep-all}}
.wrap{{max-width:720px;margin:0 auto;padding:26px 20px 70px}}
h1{{font-family:Georgia,"Nanum Myeongjo","Batang",serif;font-size:27px;letter-spacing:-.02em;margin:0 0 4px}}
.lede{{color:var(--ink3);font-size:14px;margin:0 0 14px}}
.top{{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:13px;color:var(--ink3);margin:0 0 18px}}
.top a{{color:var(--ink3)}}
.scene{{border:1px solid var(--rule);background:var(--card);padding:18px 20px;margin:0 0 14px;min-height:120px}}
.scene .txt{{margin:0;font-size:17px}}
.scene .endtitle{{font-family:Georgia,"Nanum Myeongjo",serif;font-size:22px;margin:0 0 6px}}
.choices{{display:flex;flex-direction:column;gap:8px}}
.choices button{{font:inherit;text-align:left;padding:11px 14px;border:1px solid var(--rule);background:var(--card);color:var(--ink);cursor:pointer;border-radius:2px}}
.choices button:hover{{border-color:var(--accent);color:var(--accent)}}
.choices button .mk{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11.5px;color:var(--ink3);margin-right:8px}}
.btnrow{{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}}
.btnrow button,.btnrow a{{font:inherit;font-size:13px;padding:8px 13px;border:1px solid var(--rule);background:transparent;color:var(--ink2);cursor:pointer;text-decoration:none;border-radius:2px}}
.btnrow a:hover,.btnrow button:hover{{border-color:var(--accent);color:var(--accent)}}
.found{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;color:var(--ink3)}}
@media (max-width:560px){{.wrap{{padding:20px 14px 56px}} h1{{font-size:23px}} .scene{{padding:15px 14px}} .scene .txt{{font-size:16px}} .choices button{{padding:12px 13px;min-height:44px}} .btnrow button,.btnrow a{{min-height:40px;display:inline-flex;align-items:center}}}}

</style>
</head>
<body>
<div class="wrap">
<h1>{title}</h1>
<p class="lede">{intro}</p>
<div class="top"><a href="{backHref}">{back}</a><span class="found" id="found"></span></div>
<div class="scene" id="scene"></div>
<div class="choices" id="choices"></div>
<div class="btnrow" id="row"></div>
</div>
<script>window.SCEN={data};</script>
<script>
(function(){{
  var S=window.SCEN, KEY='family-qa.scenario.endings';
  var scene=document.getElementById('scene'), choices=document.getElementById('choices'), row=document.getElementById('row'), found=document.getElementById('found');
  function seen(){{try{{return JSON.parse(localStorage.getItem(KEY))||[];}}catch(e){{return [];}}}}
  function mark(k){{var a=seen(); if(a.indexOf(k)<0){{a.push(k); try{{localStorage.setItem(KEY,JSON.stringify(a));}}catch(e){{}}}} }}
  function paintFound(){{found.textContent=S.found.replace('{{n}}', seen().length);}}
  function show(id){{
    var n=S.nodes[id]; if(!n) return;
    scene.innerHTML='';
    choices.innerHTML=''; row.innerHTML='';
    if(n.end){{
      mark(n.end);
      var h=document.createElement('p'); h.className='endtitle'; h.textContent=n.title; scene.appendChild(h);
      var t=document.createElement('p'); t.className='txt'; t.textContent=n.t; scene.appendChild(t);
      var b1=document.createElement('button'); b1.type='button'; b1.textContent=S.restart; b1.onclick=function(){{show('start');}};
      var a1=document.createElement('a'); a1.href='{backHref}'; a1.textContent=S.back;
      row.appendChild(b1); row.appendChild(a1);
    }} else {{
      var p=document.createElement('p'); p.className='txt'; p.textContent=n.t; scene.appendChild(p);
      n.c.forEach(function(c,ix){{
        var b=document.createElement('button'); b.type='button';
        b.innerHTML='<span class="mk">'+String.fromCharCode(65+ix)+'</span>'+c[0].replace(/[<>&]/g,function(x){{return {{'<':'&lt;','>':'&gt;','&':'&amp;'}}[x];}});
        b.onclick=function(){{show(c[1]);}};
        choices.appendChild(b);
      }});
    }}
    paintFound();
    window.scrollTo({{top:0,behavior:'instant'}});
  }}
  show('start');
}})();
</script>
</body>
</html>
"""


def write_scenario():
    for lang in LANGS:
        d = SCEN[lang]
        data = json.dumps({"nodes": d["nodes"], "found": d["found"], "restart": d["restart"], "back": d["back"]},
                          ensure_ascii=False).replace("</", "<\\/")
        back = "./" if lang == "ko" else "../"
        page = SCEN_T.format(lang=lang, title=html.escape(d["title"]), intro=html.escape(d["intro"]),
                             backHref=back, back=html.escape(d["back"]), data=data)
        dest = OUT / ("scenario.html" if lang == "ko" else f"{lang}/scenario.html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
    print("scenario written")


# ---------------------------------------------------------------- badges ②
BADGE_UI = {
    "ko": {"title": "배지 컬렉션", "lede": "퀴즈·시나리오·준비 점검을 하면 배지가 열린다.", "earned": "획득 {n}/{m}", "back": "← 퀴즈로", "locked": "미획득"},
    "en": {"title": "Badge collection", "lede": "Badges unlock as you take the quiz, play the scenario and run the readiness check.", "earned": "Earned {n}/{m}", "back": "← Back to quiz", "locked": "Locked"},
    "zh": {"title": "徽章收藏", "lede": "完成测验、情景、准备自检即可解锁徽章。", "earned": "已获得 {n}/{m}", "back": "← 返回测验", "locked": "未获得"},
    "ja": {"title": "バッジコレクション", "lede": "クイズ・シナリオ・準備点検でバッジが開く。", "earned": "獲得 {n}/{m}", "back": "← クイズへ", "locked": "未獲得"},
}

BADGES = [
    {"id": "start", "sym": "◆", "ko": ("출발선", "20문항 이상 답했다"), "en": ("Starting line", "Answered 20+ questions"), "zh": ("起跑线", "已答 20 题以上"), "ja": ("スタートライン", "20問以上回答した")},
    {"id": "near", "sym": "▲", "ko": ("근접 만전", "90% 이상"), "en": ("Near-perfect", "90% or more"), "zh": ("接近满分", "90% 以上"), "ja": ("あと一歩", "90%以上")},
    {"id": "perfect", "sym": "★", "ko": ("만전", "24/24"), "en": ("Full mastery", "24/24"), "zh": ("满分", "24/24"), "ja": ("満点", "24/24")},
    {"id": "water", "sym": "▽", "ko": ("물·식량 달인", "물·식량 절 전부 정답"), "en": ("Water & food expert", "All questions in the water & food section correct"), "zh": ("水粮达人", "水·粮食部分全部正确"), "ja": ("水・食料マスター", "水・食料セクション全問正解")},
    {"id": "radio", "sym": "≈", "ko": ("라디오 장인", "정보 절 전부 정답"), "en": ("Radio master", "All questions in the information section correct"), "zh": ("收音机大师", "信息部分全部正确"), "ja": ("ラジオ名人", "情報セクション全問正解")},
    {"id": "story", "sym": "◇", "ko": ("시나리오 탐험가", "엔딩 3개 모두 발견"), "en": ("Scenario explorer", "Found all 3 endings"), "zh": ("情景探索者", "发现全部 3 个结局"), "ja": ("シナリオ探検家", "3つの結末をすべて発見")},
    {"id": "plan", "sym": "□", "ko": ("준비 점검", "지침서 09절 12문항 응답"), "en": ("Readiness check", "Answered all 12 items of section 09"), "zh": ("准备自检", "完成第 09 节 12 题"), "ja": ("準備点検", "指針09節 12問に回答")},
    {"id": "plan24", "sym": "■", "ko": ("준비 만전", "지침서 09절 24점"), "en": ("Readiness perfect", "24/24 on the section 09 check"), "zh": ("准备满分", "第 09 节 24 分"), "ja": ("準備満点", "09節 24点")},
    {"id": "group", "sym": "●", "ko": ("가족 대원", "가족 코드 등록"), "en": ("Family member", "Registered a family code"), "zh": ("家庭成员", "已登记家庭代码"), "ja": ("家族メンバー", "家族コードを登録")},
    {"id": "daily", "sym": "○", "ko": ("오늘의 도전", "오늘의 도전 완료"), "en": ("Daily challenge", "Completed a daily challenge"), "zh": ("每日挑战", "完成每日挑战"), "ja": ("今日の挑戦", "今日の挑戦を完了")},
    {"id": "combo", "sym": "⊕", "ko": ("합산 90%", "행동+준비 48점 중 44점 이상"), "en": ("Combined 90%", "44+ of 48 across quiz + readiness"), "zh": ("合计 90%", "行动+准备合计 44/48 以上"), "ja": ("合計90%", "行動+準備 48点中44点以上")},
    {"id": "practice", "sym": "↺", "ko": ("복구", "오답 복습 완료"), "en": ("Recovered", "Finished the wrong-answer review"), "zh": ("恢复", "完成错题复习"), "ja": ("回復", "間違い復習を完了")},
]

BADGE_T = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root{{--paper:#f7f4ec;--paper2:#efeadd;--ink:#17160f;--ink2:#403d33;--ink3:#6c675a;--rule:#d9d2bf;--accent:#b23a12;--card:#fbf9f2}}
html[data-theme=dark]{{--paper:#16150f;--paper2:#22201a;--ink:#f0ecdf;--ink2:#cfc9b8;--ink3:#a09a86;--rule:#3b372c;--accent:#e0703c;--card:#1c1a14}}
body{{margin:0;background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic","Hiragino Sans",sans-serif;font-size:15px;line-height:1.6}}
.wrap{{max-width:820px;margin:0 auto;padding:26px 20px 70px}}
h1{{font-family:Georgia,"Nanum Myeongjo","Batang",serif;font-size:27px;letter-spacing:-.02em;margin:0 0 4px}}
.lede{{color:var(--ink3);font-size:14px;margin:0 0 10px}}
.top{{display:flex;justify-content:space-between;font-size:13px;color:var(--ink3);margin:0 0 16px}}
.top a{{color:var(--ink3)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}}
.badge{{display:flex;gap:10px;align-items:flex-start;border:1px solid var(--rule);background:var(--card);padding:11px 12px;border-radius:2px}}
.badge .sym{{font-size:22px;line-height:1.1;color:var(--ink3);font-family:ui-monospace,Menlo,Consolas,monospace}}
.badge.on{{border-color:var(--accent)}}
.badge.on .sym{{color:var(--accent)}}
.badge .nm{{font-weight:600;font-size:14px}}
.badge .ds{{font-size:12px;color:var(--ink3)}}
.badge.off{{opacity:.6}}
.badge.off .nm::after{{content:" · {locked}";font-weight:400;font-size:11px;color:var(--ink3)}}
@media (max-width:560px){{.wrap{{padding:20px 14px 56px}} h1{{font-size:23px}} .grid{{gap:8px}} .badge{{padding:10px 11px}}}}

</style>
</head>
<body>
<div class="wrap">
<h1>{title}</h1>
<p class="lede">{lede}</p>
<div class="top"><a href="{backHref}">{back}</a><span id="earned"></span></div>
<div class="grid" id="grid"></div>
</div>
<script>window.BQ={qmeta}; window.BU={ui};</script>
<script>
(function(){{
  var Q=window.BQ, U=window.BU;
  function j(k,d){{try{{var v=localStorage.getItem(k); return v?JSON.parse(v):d;}}catch(e){{return d;}}}}
  var answers=j('family-qa.answers',{{}}), first=j('family-qa.first',{{}});
  var prof=j('family-qa.profile',null), plan=j('family-plan.v2',{{}});
  var end=j('family-qa.scenario.endings',[]), daily=j('family-qa.daily',null), prac=j('family-qa.practice.done',null);
  var answered=Object.keys(answers).length;
  var right=0; Q.forEach(function(q){{ if(first[q.id]===q.a) right++; }});
  function secAll(sec){{ var qs=Q.filter(function(q){{return q.sec===sec;}}); return qs.length>0 && qs.every(function(q){{return first[q.id]===q.a;}}); }}
  var pn=0, ps=0;
  for(var k in plan){{ if(/^q\\d+$/.test(k)){{ pn++; var oi=parseInt(plan[k],10); if(oi>=0&&oi<=2) ps+=2-oi; }} }}
  var cond={{
    start: answered>=20,
    near: right/Q.length>=0.9,
    perfect: right===Q.length,
    water: secAll(3),
    radio: secAll(2),
    story: (end||[]).length>=3,
    plan: pn>=12,
    plan24: pn>=12 && ps===24,
    group: !!(prof&&prof.group),
    daily: !!daily,
    combo: pn>=12 && (right+ps)>=44,
    practice: !!prac
  }};
  var g=document.getElementById('grid'), n=0;
  U.badges.forEach(function(b){{
    var on=!!cond[b.id]; if(on) n++;
    var d=document.createElement('div'); d.className='badge '+(on?'on':'off');
    d.innerHTML='<span class="sym">'+b.sym+'</span><div><div class="nm">'+b.nm+'</div><div class="ds">'+b.ds+'</div></div>';
    g.appendChild(d);
  }});
  document.getElementById('earned').textContent=U.earned.replace('{{n}}',n).replace('{{m}}',U.badges.length);
}})();
</script>
</body>
</html>
"""


def write_badges():
    qmeta = json.dumps([{"id": q["id"], "sec": q["sec"], "a": q["a"]} for q in B.Q], ensure_ascii=False)
    for lang in LANGS:
        u = BADGE_UI[lang]
        bl = [{"id": b["id"], "sym": b["sym"], "nm": b[lang][0], "ds": b[lang][1]} for b in BADGES]
        ui = {"badges": bl, "earned": u["earned"], "locked": u["locked"]}
        back = "./" if lang == "ko" else "../"
        page = BADGE_T.format(lang=lang, title=html.escape(u["title"]), lede=html.escape(u["lede"]),
                              backHref=back, back=html.escape(u["back"]), locked=html.escape(u["locked"]),
                              qmeta=qmeta, ui=json.dumps(ui, ensure_ascii=False).replace("</", "<\\/"))
        dest = OUT / ("badges.html" if lang == "ko" else f"{lang}/badges.html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
    print("badges written")


# ---------------------------------------------------------------- daily ③
DAILY_UI = {
    "ko": {"title": "오늘의 도전 — 5문항", "lede": "매일 바뀌는 5문항. 하루 한 번, 연속 일수를 쌓는다.", "streak": "연속 {n}일", "streakNone": "아직 기록 없음", "doneToday": "오늘 완료 — 내일 또", "score": "{c} / {t} 정답", "next": "다음 문제 →", "result": "결과", "retry": "다시 보기", "back": "← 퀴즈로", "q": "문제 {i} / {n}", "today": "오늘", "best": "최고 {b}/5", "plays": "참여 {p}일"},
    "en": {"title": "Daily challenge — 5 questions", "lede": "Five questions change every day. One run a day builds your streak.", "streak": "{n}-day streak", "streakNone": "No streak yet", "doneToday": "Done today — back tomorrow", "score": "{c} / {t} correct", "next": "Next →", "result": "Result", "retry": "Try again", "back": "← Back to quiz", "q": "Question {i} / {n}", "today": "Today", "best": "Best {b}/5", "plays": "{p} days played"},
    "zh": {"title": "每日挑战 — 5 题", "lede": "每天换 5 题。一天一次，累积连续天数。", "streak": "连续 {n} 天", "streakNone": "还没有记录", "doneToday": "今天已完成 — 明天再来", "score": "答对 {c} / {t}", "next": "下一题 →", "result": "结果", "retry": "再来一次", "back": "← 返回测验", "q": "第 {i} / {n} 题", "today": "今天", "best": "最佳 {b}/5", "plays": "已参与 {p} 天"},
    "ja": {"title": "今日の挑戦 — 5問", "lede": "毎日5問が入れ替わる。1日1回、連続日数を伸ばす。", "streak": "{n}日連続", "streakNone": "まだ記録なし", "doneToday": "今日は完了 — また明日", "score": "{c} / {t} 正解", "next": "次の問題 →", "result": "結果", "retry": "もう一度", "back": "← クイズへ", "q": "第{i}問 / {n}", "today": "今日", "best": "最高 {b}/5", "plays": "{p}日参加"},
}

DAILY_T = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root{{--paper:#f7f4ec;--paper2:#efeadd;--ink:#17160f;--ink2:#403d33;--ink3:#6c675a;--rule:#d9d2bf;--accent:#b23a12;--card:#fbf9f2;--ok:#1f5a4a;--bad:#a02a1f}}
html[data-theme=dark]{{--paper:#16150f;--paper2:#22201a;--ink:#f0ecdf;--ink2:#cfc9b8;--ink3:#a09a86;--rule:#3b372c;--accent:#e0703c;--card:#1c1a14;--ok:#7fb8a4;--bad:#e0703c}}
body{{margin:0;background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic","Hiragino Sans",sans-serif;font-size:15.5px;line-height:1.6}}
.wrap{{max-width:680px;margin:0 auto;padding:26px 20px 70px}}
h1{{font-family:Georgia,"Nanum Myeongjo","Batang",serif;font-size:26px;letter-spacing:-.02em;margin:0 0 4px}}
.lede{{color:var(--ink3);font-size:13.5px;margin:0 0 10px}}
.top{{display:flex;justify-content:space-between;gap:10px;font-size:13px;color:var(--ink3);margin:0 0 16px;flex-wrap:wrap}}
.top a{{color:var(--ink3)}}
.streak{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;color:var(--ink3)}}
.card{{border:1px solid var(--rule);background:var(--card);padding:16px 18px;margin:0 0 12px}}
.qt{{font-size:17px;margin:0 0 10px}}
.opts{{display:flex;flex-direction:column;gap:8px}}
.opt{{font:inherit;text-align:left;padding:10px 12px;border:1px solid var(--rule);background:var(--paper);color:var(--ink);cursor:pointer;border-radius:2px}}
.opt:hover{{border-color:var(--accent)}}
.opt.correct{{border-color:var(--ok);color:var(--ok)}}
.opt.wrong{{border-color:var(--bad);color:var(--bad)}}
.opt .mk{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11.5px;color:var(--ink3);margin-right:7px}}
.fb{{display:none;margin-top:10px;border-left:2px solid var(--rule);padding:6px 10px;font-size:13.5px;color:var(--ink2)}}
.fb.show{{display:block}}
.fb.ok{{border-left-color:var(--ok)}}
.fb.bad{{border-left-color:var(--bad)}}
.btnrow{{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}}
.btnrow button,.btnrow a{{font:inherit;font-size:13px;padding:8px 13px;border:1px solid var(--rule);background:transparent;color:var(--ink2);cursor:pointer;text-decoration:none;border-radius:2px}}
.btnrow button:hover,.btnrow a:hover{{border-color:var(--accent);color:var(--accent)}}
.res{{font-family:Georgia,"Nanum Myeongjo",serif;font-size:34px;color:var(--accent)}}
.small{{font-size:12.5px;color:var(--ink3)}}
@media (max-width:560px){{.wrap{{padding:20px 14px 56px}} h1{{font-size:22px}} .card{{padding:14px}} .opt{{padding:11px 12px;min-height:44px}} .btnrow button,.btnrow a{{min-height:40px;display:inline-flex;align-items:center}}}}

</style>
</head>
<body>
<div class="wrap">
<h1>{title}</h1>
<p class="lede">{lede}</p>
<div class="top"><a href="{backHref}">{back}</a><span class="streak" id="streak"></span></div>
<div class="card" id="card"></div>
<div class="btnrow" id="row"></div>
</div>
<script>window.DQ={data};</script>
<script>
(function(){{
  var D=window.DQ, U=D.ui, Q=D.questions, N=5;
  var card=document.getElementById('card'), row=document.getElementById('row'), streakEl=document.getElementById('streak');
  function pad(n){{return ('0'+n).slice(-2);}}
  function dsOf(d){{return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate());}}
  var now=new Date(), today=dsOf(now), yd=dsOf(new Date(now.getTime()-86400000));
  function hash(s){{var h=2166136261; for(var i=0;i<s.length;i++){{h^=s.charCodeAt(i); h=Math.imul(h,16777619);}} return h>>>0;}}
  function picks(){{
    var idx=Q.map(function(_,i){{return i;}});
    var seed=hash(today);
    for(var i=idx.length-1;i>0;i--){{ seed=(seed*1664525+1013904223)>>>0; var j=seed%(i+1); var t=idx[i]; idx[i]=idx[j]; idx[j]=t; }}
    return idx.slice(0,N);
  }}
  var list=picks(), cur=0, correct=0, locked=false;
  function st(){{try{{return JSON.parse(localStorage.getItem('family-qa.daily'))||{{}};}}catch(e){{return {{}};}}}}
  function paintTop(){{
    var s=st();
    var t = s.last===today ? U.doneToday : (s.streak ? U.streak.replace('{{n}}',s.streak) : U.streakNone);
    streakEl.textContent = t + ' · ' + U.best.replace('{{b}}', s.best||0) + ' · ' + U.plays.replace('{{p}}', s.plays||0);
  }}
  function esc(x){{return String(x).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c];}});}}
  function showEnd(){{
    card.innerHTML='<div class="res">'+U.score.replace('{{c}}',correct).replace('{{t}}',N)+'</div><p class="small" style="margin:6px 0 0">'+esc(U.streak.replace('{{n}}', (st().streak||0))) + '</p>';
    row.innerHTML='';
    var b=document.createElement('button'); b.type='button'; b.textContent=U.retry; b.onclick=function(){{init();}};
    var a=document.createElement('a'); a.href='{backHref}'; a.textContent=U.back;
    row.appendChild(b); row.appendChild(a);
    paintTop();
  }}
  function finish(){{
    var s=st();
    if(s.last!==today){{
      s.streak = (s.last===yd) ? (s.streak||0)+1 : 1;
      s.last = today;
      s.best = Math.max(s.best||0, correct);
      s.plays = (s.plays||0)+1;
      try{{localStorage.setItem('family-qa.daily', JSON.stringify(s));}}catch(e){{}}
    }}
  }}
  function showQ(){{
    locked=false;
    var q=Q[list[cur]];
    card.innerHTML='<p class="small" style="margin:0 0 6px">'+esc(U.q.replace('{{i}}',cur+1).replace('{{n}}',N))+'</p>';
    var qt=document.createElement('p'); qt.className='qt'; qt.textContent=q.q; card.appendChild(qt);
    var box=document.createElement('div'); box.className='opts'; card.appendChild(box);
    var fb=document.createElement('div'); fb.className='fb'; card.appendChild(fb);
    q.opts.forEach(function(text,ix){{
      var b=document.createElement('button'); b.type='button'; b.className='opt';
      b.innerHTML='<span class="mk">'+'ABCD'[ix]+'</span>'+esc(text);
      b.onclick=function(){{
        if(locked) return; locked=true;
        var ok=ix===q.a; if(ok) correct++;
        box.querySelectorAll('.opt').forEach(function(o,k){{ o.disabled=true; if(k===q.a) o.classList.add('correct'); }});
        if(!ok) b.classList.add('wrong');
        fb.className='fb show '+(ok?'ok':'bad');
        fb.textContent=(ok?'✓ ':'✗ ')+q.why;
        row.innerHTML='';
        var nb=document.createElement('button'); nb.type='button';
        nb.textContent = (cur===N-1) ? U.result : U.next;
        nb.onclick=function(){{ if(cur===N-1){{ finish(); showEnd(); }} else {{ cur++; showQ(); row.innerHTML=''; }} }};
        row.appendChild(nb);
      }};
      box.appendChild(b);
    }});
    row.innerHTML='';
  }}
  function init(){{ cur=0; correct=0; showQ(); paintTop(); }}
  init();
}})();
</script>
</body>
</html>
"""


def write_daily():
    for lang in LANGS:
        u = DAILY_UI[lang]
        qs = [{"id": q["id"], "q": q["q"][lang], "opts": [o[lang] for o in q["opts"]], "a": q["a"], "why": q["why"][lang]} for q in B.Q]
        data = json.dumps({"ui": u, "questions": qs}, ensure_ascii=False).replace("</", "<\\/")
        back = "./" if lang == "ko" else "../"
        page = DAILY_T.format(lang=lang, title=html.escape(u["title"]), lede=html.escape(u["lede"]),
                              backHref=back, back=html.escape(u["back"]), data=data)
        dest = OUT / ("daily.html" if lang == "ko" else f"{lang}/daily.html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
    print("daily written")


if __name__ == "__main__":
    write_scenario()
    write_badges()
    write_daily()
