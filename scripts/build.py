#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-language Family Action Orders Q&A site.
Outputs: index.html (ko), en/index.html, zh/index.html, ja/index.html
"""
import json, pathlib, html

OUT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ["ko", "en", "zh", "ja"]
LANG_LABEL = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}

SECTIONS = [
    {"ko": "원칙 — 집을 지킨다", "en": "Rule 1 — Hold your home", "zh": "原则 — 守住家", "ja": "原則 — 家を守る"},
    {"ko": "정전 — 첫 5분과 시간별 대응", "en": "Power outage — the first five minutes", "zh": "停电 — 最初 5 分钟", "ja": "停電 — 最初の5分"},
    {"ko": "정보 — 라디오로 받는다", "en": "Information — listen to the radio", "zh": "信息 — 用收音机获取", "ja": "情報 — ラジオで聞く"},
    {"ko": "물·식량 — 7일치 계산", "en": "Water and food — seven-day math", "zh": "水与食物 — 七天备量", "ja": "水・食料 — 7日分の計算"},
    {"ko": "브레이크 스톤 — 단계 전환", "en": "Braking stone — stage transitions", "zh": "制动石 — 阶段切换", "ja": "ブレーキストーン — 段階移行"},
    {"ko": "가족 — 역할과 타임라인", "en": "Family — roles and timeline", "zh": "家人 — 分工与时间线", "ja": "家族 — 役割とタイムライン"},
]

# Each question: q, opts (4 choices, first is always the correct one in data and shuffled at render? No —
# keep fixed order per language so the correct index is stable; `a` gives the correct index.)
Q = []
def add(sec, q, opts, a, why):
    Q.append({"id": f"q{len(Q)+1}", "sec": sec, "q": q, "opts": opts, "a": a, "why": why})

# ---------------- Section 0: 보호 원칙 ----------------
add(0,
    {"ko": "정전·단수·연료 부족이 시작됐을 때 가족의 기본 상태는?",
     "en": "When an outage, water cut or fuel shortage begins, what is the family's default state?",
     "zh": "停电、断水或燃料短缺开始时，家人的默认状态是？",
     "ja": "停電・断水・燃料不足が始まったとき、家族の基本状態は？"},
    [{"ko": "상황을 보려고 마트에 간다", "en": "Go to the store to see what is happening", "zh": "去超市看看情况", "ja": "店に行って様子を見る"},
     {"ko": "자기 집에 머문다", "en": "Stay in your own home", "zh": "留在自己家里", "ja": "自分の家にとどまる"},
     {"ko": "친척 집으로 이동한다", "en": "Move to a relative's house", "zh": "搬去亲戚家", "ja": "親戚の家へ移る"},
     {"ko": "차를 세우고 뉴스를 큰 소리로 본다", "en": "Watch the news loudly in the car", "zh": "在车里大声看新闻", "ja": "車の中でニュースを大音量で見る"}],
    1,
    {"ko": "정전·단수는 집에서 버티는 싸움이다. 이동은 예외로만 허용한다. (03절)",
     "en": "An outage is fought at home; movement is the exception only. (Section 03)",
     "zh": "停电、断水是守在家里的战斗；外出只是例外。（第 03 节）",
     "ja": "停電・断水は家で耐える戦い。移動は例外だけ。（03節）"})

add(0,
    {"ko": "집을 나서야 하는 ‘예외’에 해당하지 않는 것은?",
     "en": "Which of these is NOT one of the exceptions for leaving home?",
     "zh": "以下哪项不属于可以离开家的例外？",
     "ja": "家を出る例外に当てはまらないのは？"},
    [{"ko": "집 안에서 연기·화재", "en": "Fire or smoke inside", "zh": "室内起火或冒烟", "ja": "室内の火事・煙"},
     {"ko": "가스 누출 냄새", "en": "A gas leak smell", "zh": "闻到燃气泄漏", "ja": "ガス漏れの臭い"},
     {"ko": "뉴스에서 “블랙아웃 위험 상승” 보도", "en": "A news report of rising blackout risk", "zh": "新闻说停电风险上升", "ja": "ニュースの「ブラックアウト危険上昇」報道"},
     {"ko": "소방·경찰·지자체의 대피 명령", "en": "An evacuation order from authorities", "zh": "消防、警方或政府的撤离命令", "ja": "消防・警察・自治体の避難命令"}],
    2,
    {"ko": "예외는 화재·가스 누출·침수·대피 명령·응급 의료 5가지. 뉴스 경보는 대비 단계(황색)로 집을 지킨다. (03절)",
     "en": "The five exceptions are fire, gas leak, flooding, an evacuation order and a medical emergency. A news alert means stage Yellow — stay and prepare. (Section 03)",
     "zh": "例外只有五条：火灾、燃气泄漏、洪水、撤离命令、急救。新闻警报只代表黄色准备阶段。（第 03 节）",
     "ja": "例外は火災・ガス漏れ・浸水・避難命令・救急の5つ。ニュース警報は黄色の準備段階。（03節）"})

add(0,
    {"ko": "밖에 있는데 뉴스 2건과 현실 신호(신호등 고장 등)를 봤다. 가장 먼저 할 일은?",
     "en": "You are outside and see two news alerts plus a real-world sign such as dead traffic lights. First move?",
     "zh": "你在外面，看到两条新闻加上一个现实征兆（红绿灯熄灭）。第一步？",
     "ja": "外にいて、ニュース2件と現実の兆候（信号機の消灯）を見た。まず？"},
    [{"ko": "회사로 가서 업무를 본다", "en": "Go back to the office", "zh": "回公司继续上班", "ja": "会社に戻る"},
     {"ko": "즉시 집으로 가고, 가는 길에 현금·물을 한 번에 확보한다", "en": "Head home at once; grab cash and water in one stop on the way", "zh": "立刻回家，顺路用现金一次买齐水和必需品", "ja": "すぐ家へ帰り、途中で現金と水を一度に確保"},
     {"ko": "친구에게 전화해 한 시간 수다를 떤다", "en": "Call a friend for an hour", "zh": "给朋友打一小时电话", "ja": "友達と1時間電話"},
     {"ko": "SNS에 상황을 올리고 반응을 본다", "en": "Post it online and watch reactions", "zh": "发到社交平台看反应", "ja": "SNSに投稿して反応を見る"}],
    1,
    {"ko": "징후를 보면 즉시 귀가. 마지막 구매는 현금을 먼저 쓴다 — 카드가 먼저 죽는다. (03절)",
     "en": "Signs mean go home now. Spend cash first for the last purchase — cards fail first. (Section 03)",
     "zh": "看到征兆立刻回家；最后采购先用现金，银行卡会先失效。（第 03 节）",
     "ja": "兆候を見たら即帰宅。最後の買い物は現金から——カードが先に使えなくなる。（03節）"})

add(0,
    {"ko": "정전 중 승강기는?",
     "en": "What about the elevator during an outage?",
     "zh": "停电时电梯怎么办？",
     "ja": "停電中のエレベーターは？"},
    [{"ko": "119를 누르면 안전하니 탄다", "en": "Take it — 911 will come", "zh": "可以坐，119 会来", "ja": "119を押せば安全なので乗る"},
     {"ko": "타지 않고 계단을 이용한다", "en": "Do not take it; use the stairs", "zh": "不要坐，走楼梯", "ja": "乗らずに階段を使う"},
     {"ko": "아파트 직원이 오면 타도 된다", "en": "Fine if building staff are there", "zh": "有物业人员就可以坐", "ja": "職員がいれば乗る"},
     {"ko": "내려갈 때만 탄다", "en": "Only when going down", "zh": "只在回家时坐", "ja": "降りるときだけ乗る"}],
    1,
    {"ko": "정전 중 갇힘을 막는다. (04절)",
     "en": "Prevent being trapped when the grid is down. (Section 04)",
     "zh": "防止停电时被困在电梯里。（第 04 节）",
     "ja": "停電中の閉じ込めを防ぐ。（04節）"})

# ---------------- Section 1: 정전 ----------------
add(1,
    {"ko": "정전 직후 조명으로 가장 안전한 것은?",
     "en": "What is the safest light right after the power drops?",
     "zh": "停电后最安全的照明是？",
     "ja": "停電直後の照明で最も安全なのは？"},
    [{"ko": "촛불", "en": "A candle", "zh": "蜡烛", "ja": "ろうそく"},
     {"ko": "LED 랜턴·손전등", "en": "An LED lantern or flashlight", "zh": "LED 提灯或手电", "ja": "LEDランタン・懐中電灯"},
     {"ko": "휴대폰 손전등만", "en": "The phone flashlight only", "zh": "只用手机手电", "ja": "スマホのライトだけ"},
     {"ko": "가스레인지 불", "en": "A gas stove flame", "zh": "燃气灶火苗", "ja": "ガスコンロの火"}],
    1,
    {"ko": "촛불은 정전 시 화재 1순위. 휴대폰은 절전 대상이라 배터리를 아낀다. (04·10절)",
     "en": "Candles are the top fire cause in outages; the phone battery is your lifeline and must be saved. (Sections 04, 10)",
     "zh": "蜡烛是停电时火灾的第一位原因；手机电量是生命线，要省着用。（第 04、10 节）",
     "ja": "ろうそくは停電時の火災第一位。スマホの電池は命綱なので節約する。（04・10節）"})

add(1,
    {"ko": "냉장고 문을 닫아 둘 때 음식이 안전한 시간은?",
     "en": "How long does food stay safe in a closed refrigerator?",
     "zh": "冰箱关着门，食物能安全多久？",
     "ja": "冷蔵庫の扉を閉めたまま食品が安全な時間は？"},
    [{"ko": "1시간", "en": "1 hour", "zh": "1 小时", "ja": "1時間"},
     {"ko": "4시간", "en": "4 hours", "zh": "4 小时", "ja": "4時間"},
     {"ko": "12시간", "en": "12 hours", "zh": "12 小时", "ja": "12時間"},
     {"ko": "24시간", "en": "24 hours", "zh": "24 小时", "ja": "24時間"}],
    1,
    {"ko": "FDA·CDC 기준 4시간. 냉동실은 가득 채우면 48시간, 반만 차면 24시간. (04절)",
     "en": "FDA/CDC says 4 hours. A full freezer holds 48 hours, a half-full one 24. (Section 04)",
     "zh": "FDA/CDC 标准：4 小时。冷冻室装满 48 小时，半满 24 小时。（第 04 节）",
     "ja": "FDA・CDC基準で4時間。冷凍室は満杯48時間、半分24時間。（04節）"})

add(1,
    {"ko": "정전 중 발전기를 쓰는 옳은 방법은?",
     "en": "What is the right way to run a generator during an outage?",
     "zh": "停电时发电机的正确用法是？",
     "ja": "停電中、発電機の正しい使い方は？"},
    [{"ko": "베란다에 두고 문을 살짝 닫는다", "en": "On the balcony, door left ajar", "zh": "放阳台，门留条缝", "ja": "ベランダに置いて扉を少し開ける"},
     {"ko": "창문 밖 3m 이상 떨어진 야외에서만 쓴다", "en": "Outdoors only, at least 3 m from windows", "zh": "只在室外、离窗户 3 米以上", "ja": "屋外のみ、窓から3m以上離す"},
     {"ko": "주방에 두고 후드를 켠다", "en": "In the kitchen with the hood on", "zh": "放厨房并开抽油烟机", "ja": "台所で換気扇を回す"},
     {"ko": "욕실에 두고 환풍기를 켠다", "en": "In the bathroom with the fan on", "zh": "放浴室并开排风扇", "ja": "浴室で換気扇を回す"}],
    1,
    {"ko": "일산화탄소는 냄새가 없고 수면 중 사망에 이른다. 아파트 실내·베란다 사용 금지. (04·10절)",
     "en": "Carbon monoxide is odourless and kills in sleep. Never indoors or on an apartment balcony. (Sections 04, 10)",
     "zh": "一氧化碳没有气味，睡梦中可致死。室内或阳台严禁使用。（第 04、10 节）",
     "ja": "一酸化炭素は無臭で、眠っている間に命を奪う。室内・ベランダは禁止。（04・10節）"})

add(1,
    {"ko": "전기가 돌아오면 어떻게 하나?",
     "en": "What do you do when the power returns?",
     "zh": "恢复来电时该怎么做？",
     "ja": "電気が戻ったときは？"},
    [{"ko": "아무것도 하지 않고 그대로 둔다", "en": "Leave everything as it is", "zh": "什么都不管", "ja": "そのまま"},
     {"ko": "TV·컴퓨터·정수기 플러그를 뺐다가 1~2분 뒤 다시 꽂는다", "en": "Plug TV, PC and water purifier out, then back in 1–2 minutes later", "zh": "先拔掉电视、电脑、净水器，过 1~2 分钟再插回", "ja": "テレビ・PC・浄水器のプラグを抜き、1〜2分後に差す"},
     {"ko": "모든 기기를 동시에 켠다", "en": "Switch everything on at once", "zh": "同时把全部电器打开", "ja": "全機器を同時に点ける"},
     {"ko": "냉장고를 열어 상태를 확인한다", "en": "Open the fridge to check it", "zh": "先开冰箱检查", "ja": "冷蔵庫を開けて確認する"}],
    1,
    {"ko": "복귀 시 전압이 튀어 전자기기를 망가뜨릴 수 있다. 플러그를 빼 두는 것이 예방책. (04절)",
     "en": "Return voltage surges can kill electronics. Unplugging is the prevention. (Section 04)",
     "zh": "回电瞬间的电压冲击会损坏电器，提前拔插头就是预防。（第 04 节）",
     "ja": "復旧時の電圧サージで機器が壊れる。プラグを抜いておくのが予防。（04節）"})

# ---------------- Section 2: 정보 ----------------
add(2,
    {"ko": "정전이 길어질 때 가장 먼저 켜는 것은?",
     "en": "With a long outage, what do you switch on first?",
     "zh": "长时间停电时，最先打开什么？",
     "ja": "停電が長引くとき、最初に点けるものは？"},
    [{"ko": "유튜브", "en": "YouTube", "zh": "YouTube", "ja": "YouTube"},
     {"ko": "KBS 1라디오", "en": "NOAA Weather Radio (US) / BBC Radio 4 (UK)", "zh": "中央广播电视总台「中国之声」", "ja": "NHKラジオ第1（NHK AM）"},
     {"ko": "카카오톡 그룹방", "en": "The group chat", "zh": "微信群聊", "ja": "グループチャット"},
     {"ko": "신문 앱", "en": "A news app", "zh": "新闻 App", "ja": "ニュースアプリ"}],
    1,
    {"ko": "인터넷·앱이 먼저 죽고 라디오가 살아남는다. 한국의 법정 재난방송 주관은 KBS 1라디오. (05절)",
     "en": "Internet and apps die first; the radio survives. In the US, NOAA Weather Radio is the all-hazards network; in the UK, BBC Radio 4 carries emergency bulletins. (Section 05)",
     "zh": "网络和应用最先断，收音机还在。中国之声是国家应急广播，灾时发布权威信息。 (05节)",
     "ja": "ネットとアプリが先に止まり、ラジオが生き残る。NHKは災害対策基本法の指定公共機関で、緊急警報放送も担う。 (05節)"})

add(2,
    {"ko": "서울·수도권 KBS 1라디오 주파수는?",
     "en": "In the United States, which band carries NOAA Weather Radio all-hazards broadcasts?",
     "zh": "北京地区「中国之声」（国家应急广播）的频率是？",
     "ja": "東京のNHKラジオ第1（NHK AM）の周波数は？"},
    [{"ko": "FM 97.3 / AM 711", "en": "162.400–162.550 MHz (7 channels)", "zh": "FM 106.1 / AM 639", "ja": "AM 594 kHz"},
     {"ko": "FM 91.9 / AM 900", "en": "AM 594 kHz", "zh": "FM 99.0 / AM 540", "ja": "AM 666 kHz"},
     {"ko": "FM 103.7 / AM 711", "en": "LW 198 kHz", "zh": "FM 89.3 / AM 981", "ja": "AM 729 kHz"},
     {"ko": "FM 95.9 / AM 657", "en": "FM 88–108 MHz", "zh": "FM 103.9 / AM 711", "ja": "AM 828 kHz"}],
    0,
    {"ko": "서울 97.3 / 711. 103.7은 부산, 95.9는 MBC 표준FM. (05절)",
     "en": "NOAA Weather Radio broadcasts between 162.400 and 162.550 MHz. In the UK, BBC Radio 4 longwave is 198 kHz. (Section 05)",
     "zh": "北京 FM 106.1 / AM 639。全国中波 639·756·945·981·1008·1134·1377·1422·1539·1593 kHz；上海 FM 99.0 / AM 540，广州 FM 89.3，成都 FM 97.0。 (05节)",
     "ja": "東京は AM 594 kHz。大阪 666、名古屋 729、札幌 567、福岡 612 kHz。NHK-FM は東京 82.5 MHz。 (05節)"})

add(2,
    {"ko": "비상용 라디오 고르는 기준으로 맞지 않는 것은?",
     "en": "Which is NOT a criterion for an emergency radio?",
     "zh": "以下哪项不是选应急收音机的标准？",
     "ja": "非常用ラジオの基準で当てはまらないのは？"},
    [{"ko": "AM·FM 둘 다 수신된다", "en": "Receives both AM and FM", "zh": "同时接收 AM 和 FM", "ja": "AM・FM両方受信できる"},
     {"ko": "수동 발전·태양광 충전이 된다", "en": "Hand crank and solar charging", "zh": "手摇发电和太阳能充电", "ja": "手回し発電・太陽光充電ができる"},
     {"ko": "AA 건전지로도 작동한다", "en": "Runs on AA batteries", "zh": "可用 AA 电池工作", "ja": "AA電池でも動く"},
     {"ko": "블루투스 스피커 기능이 풍부해야 한다", "en": "Needs rich Bluetooth speaker features", "zh": "蓝牙音箱功能要丰富", "ja": "Bluetoothスピーカー機能が豊富であること"}],
    3,
    {"ko": "핵심은 AM+FM, 수동 충전, 건전지 호환. 부가 기능은 기준이 아니다. (05절)",
     "en": "The list is AM+FM, crank/solar charging and battery backup. Extras are not criteria. (Section 05)",
     "zh": "核心是 AM+FM、手摇/太阳能充电、AA 备用电池；附加功能不是标准。（第 05 节）",
     "ja": "核心はAM+FM、手回し/太陽光、乾電池対応。付加機能は基準ではない。（05節）"})

add(2,
    {"ko": "정전 중 정보를 받는 바른 태도는?",
     "en": "What is the right information habit during an outage?",
     "zh": "停电时获取信息的正确习惯是？",
     "ja": "停電中の情報の正しい習慣は？"},
    [{"ko": "카톡으로 돌아온 내용을 모두 믿는다", "en": "Trust every forwarded chat message", "zh": "所有转发的消息都信", "ja": "転送された連絡を全部信じる"},
     {"ko": "하루 종일 라디오를 최대 음량으로 튼다", "en": "Keep the radio at full volume all day", "zh": "整天最大音量开收音机", "ja": "一日中最大音量でラジオを流す"},
     {"ko": "30분 단위 정시 뉴스만 짧게 듣고, 정부·지자체·KBS 등 2~3개 출처를 확인한다", "en": "Listen briefly to hourly news every 30 minutes and check two or three sources such as the government and KBS", "zh": "每 30 分钟短听一次整点新闻，并核对政府、KBS 等 2~3 个来源", "ja": "30分ごとに定時ニュースを短く聞き、政府・KBSなど2〜3の出所を確認する"},
     {"ko": "유튜브 캡처 영상이 가장 빠르다", "en": "Video screenshots are fastest", "zh": "视频截图最快", "ja": "動画のスクショが一番速い"}],
    2,
    {"ko": "배터리와 정신력을 아끼고, 출처가 둘 이상 확인된 내용만 행동 근거로 삼는다. (05절)",
     "en": "Save battery and nerves; act only on what two or more sources confirm. (Section 05)",
     "zh": "省电省精神；只有两个以上来源确认的内容才可作为行动依据。（第 05 节）",
     "ja": "電池と気力を節約し、二つ以上の出所で確認できた内容だけを行動の根拠にする。（05節）"})

# ---------------- Section 3: 물·식량 ----------------
add(3,
    {"ko": "1인 1일 물 기준량은?",
     "en": "What is the water standard per person per day?",
     "zh": "每人每天的水标准量是？",
     "ja": "1人1日の水の基準量は？"},
    [{"ko": "1L", "en": "1 L", "zh": "1 升", "ja": "1L"},
     {"ko": "2L", "en": "2 L", "zh": "2 升", "ja": "2L"},
     {"ko": "3.8L", "en": "3.8 L", "zh": "3.8 升", "ja": "3.8L"},
     {"ko": "10L", "en": "10 L", "zh": "10 升", "ja": "10L"}],
    2,
    {"ko": "FEMA·Ready.gov 기준 1갤런 = 3.8L. 음용·조리·간단한 위생을 합친 양. (06절)",
     "en": "FEMA/Ready.gov: one gallon = 3.8 L for drinking, cooking and basic hygiene together. (Section 06)",
     "zh": "FEMA/Ready.gov：1 加仑 = 3.8 升，含饮用、烹调与简单卫生。（第 06 节）",
     "ja": "FEMA・Ready.gov：1ガロン＝3.8L。飲用・調理・簡単な衛生の合計。（06節）"})

add(3,
    {"ko": "4인 가족이 7일 버티려면 물은?",
     "en": "How much water does a family of four need for seven days?",
     "zh": "四口之家七天需要多少水？",
     "ja": "4人家族が7日間もつ水は？"},
    [{"ko": "약 40L", "en": "About 40 L", "zh": "约 40 升", "ja": "約40L"},
     {"ko": "약 70L", "en": "About 70 L", "zh": "约 70 升", "ja": "約70L"},
     {"ko": "약 106L (2L 생수 53병)", "en": "About 106 L (53 two-litre bottles)", "zh": "约 106 升（2 升瓶 53 瓶）", "ja": "約106L（2Lボトル53本）"},
     {"ko": "약 200L", "en": "About 200 L", "zh": "约 200 升", "ja": "約200L"}],
    2,
    {"ko": "4명 × 3.8L × 7일 = 106.4L. 06절 계산기로 인원을 바꿔 확인할 수 있다. (06절)",
     "en": "4 × 3.8 L × 7 days = 106.4 L. The calculator in section 06 recomputes it for your household. (Section 06)",
     "zh": "4 × 3.8 升 × 7 天 = 106.4 升。可在第 06 节的计算器按人数重算。（第 06 节）",
     "ja": "4名×3.8L×7日＝106.4L。06節の計算機で人数を変えて確認できる。（06節）"})

add(3,
    {"ko": "흐린 수돗물을 마시는 옳은 방법은?",
     "en": "What is the right way to make cloudy tap water safe?",
     "zh": "浑浊的自来水，正确做法是？",
     "ja": "濁った水道水の正しい飲み方は？"},
    [{"ko": "그냥 마신다", "en": "Drink it as it is", "zh": "直接喝", "ja": "そのまま飲む"},
     {"ko": "깨끗한 천으로 거른 뒤 1분 이상 굴려서 끓인다", "en": "Filter through a clean cloth, then bring to a rolling boil for a full minute", "zh": "用干净布过滤后翻滚煮沸 1 分钟以上", "ja": "きれいな布でこし、1分以上完全に沸騰させる"},
     {"ko": "향 첨가 표백제를 넣는다", "en": "Add scented bleach", "zh": "加香味漂白剂", "ja": "香り付き漂白剤を入れる"},
     {"ko": "얼렸다가 녹인다", "en": "Freeze it and thaw", "zh": "冻住再化开", "ja": "凍らせて溶かす"}],
    1,
    {"ko": "굴리는 끓임(rolling boil) 1분. 끓일 수 없으면 무향 5~9% 염소표백제를 3.8L당 8방울(흐린 물 16방울). 향 첨가·세제 금지. (06절)",
     "en": "Rolling boil for one minute. If you cannot boil: 8 drops of unscented 5–9% bleach per 3.8 L (16 drops if cloudy). Never scented, never detergent. (Section 06)",
     "zh": "翻滚煮沸 1 分钟。不能煮时：无香型 5~9% 漂白剂每 3.8 升 8 滴（浑浊 16 滴）；禁止加香或洗涤剂。（第 06 节）",
     "ja": "ローリングボイルで1分。沸かせないときは無香の5〜9%塩素漂白剤を3.8Lに8滴（濁りは16滴）。香り付き・洗剤は禁止。（06節）"})

add(3,
    {"ko": "7일 식량의 좋은 구성은?",
     "en": "What is a good composition for seven days of food?",
     "zh": "七天食物的好组合是？",
     "ja": "7日分の食料のよい構成は？"},
    [{"ko": "조리용 식재료만 있다", "en": "Cooking ingredients only", "zh": "只有烹饪食材", "ja": "調理用食材だけ"},
     {"ko": "바로 먹는 것 60% + 조리하는 것 40%", "en": "60% ready-to-eat + 40% to cook", "zh": "即食 60% + 烹调 40%", "ja": "すぐ食べるもの60%＋調理40%"},
     {"ko": "과자·사탕만 있다", "en": "Candy and sweets only", "zh": "只有糖果", "ja": "お菓子だけ"},
     {"ko": "냉동식품만 있다", "en": "Frozen food only", "zh": "只有冷冻食品", "ja": "冷凍食品だけ"}],
    1,
    {"ko": "조리는 가스와 물을 쓴다. 정전 2일째부터 조리를 줄이고 즉석식으로 전환. 1인 1일 2,000kcal. (06절)",
     "en": "Cooking needs gas and water. Cut cooking from day two and switch to ready-to-eat. 2,000 kcal per person per day. (Section 06)",
     "zh": "烹调要燃气和水，从第二天起减少烹调，改用即食食品。每人每天 2,000 千卡。（第 06 节）",
     "ja": "調理はガスと水が要る。2日目から減らして即食へ。1人1日2,000kcal。（06節）"})

# ---------------- Section 4: 브레이크 스톤 ----------------
add(4,
    {"ko": "브레이크 스톤 — 단계 전환은 무엇으로 판단하나?",
     "en": "Braking stone — what decides a stage change?",
     "zh": "制动石 — 阶段切换靠什么判断？",
     "ja": "ブレーキストーン — 段階の切り替えは何で判断する？"},
    [{"ko": "기분과 느낌", "en": "Mood and feeling", "zh": "心情和感觉", "ja": "気分や勘"},
     {"ko": "뉴스 2건 + 현실 신호 1건 같은 미리 정한 신호", "en": "Pre-set signals such as two news items plus one real-world sign", "zh": "预先定好的信号：两条新闻加一个现实征兆", "ja": "ニュース2件＋現実の兆候1件など、あらかじめ決めた信号"},
     {"ko": "이웃이 먼저 움직이면 따라간다", "en": "Follow the neighbours", "zh": "跟着邻居", "ja": "隣に合わせる"},
     {"ko": "119에 물어보고 정한다", "en": "Call 911 and ask", "zh": "打 119 问", "ja": "119に聞く"}],
    1,
    {"ko": "전환은 감정이 아니라 신호로. 신호를 보면 8시간 안에 실행한다. (07절)",
     "en": "Stages follow signals, not feelings. Act within eight hours of seeing them. (Section 07)",
     "zh": "切换靠信号不靠情绪；看到信号 8 小时内执行。（第 07 节）",
     "ja": "段階は感情ではなく信号。兆候を見たら8時間以内に実行。（07節）"})

add(4,
    {"ko": "‘황색(징후)’ 단계에서 24시간 안에 하는 일은?",
     "en": "What happens within 24 hours at Yellow (signs)?",
     "zh": "“黄色（征兆）”阶段 24 小时内做什么？",
     "ja": "「黄色（兆候）」段階で24時間以内にやることは？"},
    [{"ko": "이사 갈 집을 계약한다", "en": "Sign a lease on a new home", "zh": "签一份新房子的租约", "ja": "引っ越し先を契約する"},
     {"ko": "생수 2일분 추가, 현금 인출, 차량 연료, 파워뱅크·라디오 배터리 만충, 가족에게 공유", "en": "Add two days of water, withdraw cash, fill the car, charge power banks and radio batteries, tell the family", "zh": "多备两天水、取现金、加油、充满充电宝和收音机电池、通知家人", "ja": "水を2日分追加、現金引き出し、給油、モバイルバッテリーとラジオの電池を満充電、家族に共有"},
     {"ko": "모든 전자기기를 끊어 버린다", "en": "Cut all electrical power", "zh": "切断所有电源", "ja": "すべての電源を切る"},
     {"ko": "아이를 학교에서 데려와 방에 가둔다", "en": "Pull the children out of school and lock them in a room", "zh": "把孩子从学校接回并锁进房间", "ja": "子どもを学校から連れ戻して部屋に閉じ込める"}],
    1,
    {"ko": "황색 행동 목록. 징후 단계는 준비 단계이지 공포 단계가 아니다. (07절)",
     "en": "The Yellow list. ‘Signs’ is a preparation stage, not a panic stage. (Section 07)",
     "zh": "黄色行动清单。征兆阶段是准备阶段，不是恐慌阶段。（第 07 节）",
     "ja": "黄色の行動リスト。兆候段階は準備であり、恐慌ではない。（07節）"})

add(4,
    {"ko": "정전이 3일 이상 계속되는 ‘적색’ 단계에서 맞는 것은?",
     "en": "At Red (an outage lasting three days or more), which is right?",
     "zh": "停电超过三天的“红色”阶段，正确的是？",
     "ja": "停電が3日以上続く「赤色」段階で正しいのは？"},
    [{"ko": "물 배급 1인 2L/일, 조리 1일 1회, 이동 금지, 가족은 한 방에 모임", "en": "Ration water at 2 L per person per day, cook once a day, no travel, gather the family in one room", "zh": "每人每天 2 升配给，每天只煮一次，不外出，全家待在一个房间", "ja": "水を1人1日2Lで配給、調理は1日1回、移動禁止、家族は一部屋に集まる"},
     {"ko": "시내에 나가 전기가 있는 카페를 찾는다", "en": "Go downtown looking for a café with power", "zh": "进城找有电的咖啡店", "ja": "街に出て電気のあるカフェを探す"},
     {"ko": "냉장고를 자주 열어 음식 상태를 확인한다", "en": "Open the fridge often to check the food", "zh": "经常开冰箱检查食物", "ja": "冷蔵庫をよく開けて確認する"},
     {"ko": "물을 아끼려고 마시는 양을 줄인다", "en": "Drink less water to make it last", "zh": "少喝水来省水", "ja": "水を節約して飲む量を減らす"}],
    0,
    {"ko": "적색 행동. 음용 물을 줄이는 것은 가장 위험한 ‘절약’이다. (07절)",
     "en": "Red actions. Cutting drinking water is the most dangerous form of saving. (Section 07)",
     "zh": "红色行动。少喝饮用水是最危险的“节约”。（第 07 节）",
     "ja": "赤色の行動。飲用の水を減らすのは最も危険な節約。（07節）"})

add(4,
    {"ko": "‘흑색(사회 혼란)’ 단계의 행동으로 맞는 것은?",
     "en": "At Black (civil unrest), which is right?",
     "zh": "“黑色（社会混乱）”阶段的正确行动是？",
     "ja": "「黒色（社会の混乱）」段階の正しい行動は？"},
    [{"ko": "외출 금지, 문단속, 불빛·소음 최소화, 배낭을 묶어 즉시 대피 준비", "en": "No going out, lock doors, minimise light and noise, keep a packed bag ready to leave at once", "zh": "不外出，锁门，减少灯光和声音，背包打好随时撤离", "ja": "外出禁止、戸締り、光と音を最小化、バッグをまとめ即避難準備"},
     {"ko": "거리로 나가 정보를 수집한다", "en": "Go out to gather information", "zh": "上街收集信息", "ja": "街に出て情報収集"},
     {"ko": "모든 불을 켜 두어 우리 집 위치를 표시한다", "en": "Keep all the lights on to mark the house", "zh": "把所有灯都开着做标记", "ja": "全ての灯りをつけて目印にする"},
     {"ko": "경찰의 지시를 무시하고 자기 판단으로 움직인다", "en": "Ignore police instructions and act on your own judgement", "zh": "无视警方指令，自己判断", "ja": "警察の指示を無視して自分で動く"}],
    0,
    {"ko": "흑색 행동. 당국 지시만 따른다. 집을 지키되 떠날 준비도 묶어 둔다. (07절)",
     "en": "Black actions. Follow only the authorities; hold the house but keep a bag ready. (Section 07)",
     "zh": "黑色行动；只听从官方指示。守住家，同时把背包准备好。（第 07 节）",
     "ja": "黒色の行動。当局の指示だけに従い、家を守りつつバッグも用意する。（07節）"})

# ---------------- Section 5: 가족 ----------------
add(5,
    {"ko": "정전이 시작되면 가족 체크인 규칙은?",
     "en": "What is the family check-in rule when the outage starts?",
     "zh": "停电开始后，家人的报平安规则是？",
     "ja": "停電が始まったときの家族の確認ルールは？"},
    [{"ko": "하루 3번 정해진 시각(아침·오후·밤)에 짧은 문자로 확인한다", "en": "Three set times a day (morning, afternoon, night), confirmed by a short text", "zh": "每天三次固定时间（早、午、晚）发一条短信", "ja": "1日3回決まった時刻（朝・午後・夜）に短いメッセージで確認"},
     {"ko": "가능한 한 계속 통화한다", "en": "Stay on a call as much as possible", "zh": "尽量一直打电话", "ja": "できるだけずっと通話する"},
     {"ko": "필요할 때만 연락한다", "en": "Contact only if something comes up", "zh": "需要时才联系", "ja": "必要時だけ連絡する"},
     {"ko": "SNS에 위치를 계속 공유한다", "en": "Share the location on social media continuously", "zh": "在社交平台持续共享位置", "ja": "SNSで位置を共有し続ける"}],
    0,
    {"ko": "휴대폰 배터리를 아낀다. 기본 시각은 오전 9시·오후 3시·밤 9시. (04·08절)",
     "en": "Save the phone battery. Default times: 9 am, 3 pm and 9 pm. (Sections 04, 08)",
     "zh": "节省手机电量。默认时间：上午 9 点、下午 3 点、晚上 9 点。（第 04、08 节）",
     "ja": "スマホの電池を節約。基本は午前9時・午後3時・夜9時。（04・08節）"})

add(5,
    {"ko": "정전 첫날(D+1)에 할 일은?",
     "en": "What do you do on day one (D+1) of an outage?",
     "zh": "停电第一天（D+1）做什么？",
     "ja": "停電初日（D+1）にすることは？"},
    [{"ko": "상하기 쉬운 냉장고 음식부터 조리해 먹고, 남은 물·식량을 종이에 기록한다", "en": "Cook and eat the perishables from the fridge first; write down the water and food that remain", "zh": "先煮食容易坏的冰箱食物，把剩余的水和食物写在纸上", "ja": "傷みやすい冷蔵庫の食品から調理して食べ、残りの水・食料を紙に記録する"},
     {"ko": "냉동실을 비워서 정리한다", "en": "Empty the freezer", "zh": "清空冷冻室", "ja": "冷凍室を空にする"},
     {"ko": "모든 음식을 버린다", "en": "Throw all the food away", "zh": "把食物全扔了", "ja": "食品を全部捨てる"},
     {"ko": "물을 모두 써 버린다", "en": "Use up the water", "zh": "把水用完", "ja": "水を使い切る"}],
    0,
    {"ko": "‘냉장고 소모전’ 뒤 잔량을 기록한다. 기록이 다음 날 배급의 기준이 된다. (08절)",
     "en": "The fridge burn-down, then record what is left — that record becomes tomorrow's ration basis. (Section 08)",
     "zh": "冰箱清仓战之后记录剩余量，这份记录是之后配给的依据。（第 08 节）",
     "ja": "冷蔵庫の消費戦のあとに残量を記録。その記録が翌日の配給の基準になる。（08節）"})

add(5,
    {"ko": "가족 역할표에 있어야 할 역할이 아닌 것은?",
     "en": "Which role does NOT belong on the family role sheet?",
     "zh": "以下哪个不是家庭分工表里应有的角色？",
     "ja": "家族の役割表にあるべきでないものは？"},
    [{"ko": "총괄 — 단계 판단, 라디오 뉴스 정리", "en": "Lead — judges the stage, keeps the radio notes", "zh": "总指挥 — 判断阶段、整理收音机消息", "ja": "統括 — 段階判断、ラジオの要約"},
     {"ko": "물·식량 담당 — 재고 파악과 배급", "en": "Water and food — stock count and ration", "zh": "水与食物 — 盘点库存与配给", "ja": "水・食料 — 在庫確認と配給"},
     {"ko": "전력·조명 담당 — 파워뱅크·배터리", "en": "Power and light — power banks and batteries", "zh": "电力与照明 — 充电宝和电池", "ja": "電力・照明 — モバイルバッテリーと電池"},
     {"ko": "SNS 홍보 담당 — 상황을 널리 알린다", "en": "Social media PR — broadcast the situation widely", "zh": "社交媒体宣传 — 广泛发布情况", "ja": "SNS広報 — 状況を広く発信する"}],
    3,
    {"ko": "역할은 총괄·물식량·전력조명·안전·어린이 5개. 대외 홍보는 역할이 아니다. (08절)",
     "en": "The five roles are lead, water/food, power/light, safety and children. Public posting is not one of them. (Section 08)",
     "zh": "五个角色：总指挥、水/食物、电力/照明、安全、孩子。对外发布不在其中。（第 08 节）",
     "ja": "役割は統括・水食料・電力照明・安全・子どもの5つ。対外発信は役割ではない。（08節）"})

add(5,
    {"ko": "이 지침에서 가족에게 가장 먼저 가르치는 문장은?",
     "en": "Which sentence do you teach the family first?",
     "zh": "这份指令中，最先教给家人的一句话是？",
     "ja": "この指針で家族に最初に教える言葉は？"},
    [{"ko": "“곧 세상이 끝난다”", "en": "\u201cThe end is near\u201d", "zh": "“末日要来了”", "ja": "「もうすぐ世の終わりだ」"},
     {"ko": "“우리는 집에서 버틴다. 물·식량은 일주일치가 있고, 라디오로 다음을 본다”", "en": "\u201cWe hold out at home. Water and food last a week, and the radio tells us what is next\u201d", "zh": "“我们留在家里撑住。水和食物够一周，收音机会告诉我们下一步”", "ja": "「私たちは家で耐える。水と食料は一週間分、次はラジオで見る」"},
     {"ko": "“비상식량을 다 먹어 치운다”", "en": "\u201cEat all the emergency food now\u201d", "zh": "“把应急食物全吃掉”", "ja": "「非常食を全部食べる」"},
     {"ko": "“밖에 나가 도와줄 사람을 찾는다”", "en": "\u201cGo outside and find help\u201d", "zh": "“出去找人帮忙”", "ja": "「外に出て助けを探す」"}],
    1,
    {"ko": "가족에게는 공포가 아니라 사실과 절차를 말한다. (03·08절)",
     "en": "Give the family facts and procedure, not fear. (Sections 03, 08)",
     "zh": "对家人说的是事实与步骤，不是恐惧。（第 03、08 节）",
     "ja": "家族には恐怖ではなく、事実と手順を伝える。（03・08節）"})

UI = {
    "ko": {
        "kicker": "가족 행동명령서 · 점검 퀴즈",
        "h1": "지침이<br>몸에<br><em>박혔는가</em>",
        "lede": "『가족 행동명령서』의 모든 절을 24개 질문으로 점검합니다. 보기를 고르면 즉시 정답과 해설이 나오고, 마지막에 숙달도 점수가 표시됩니다.",
        "summaryTitle": "지침 5줄 요약",
        "summary": [
            "집을 나서지 않는다. 화재·가스 누출·침수·대피 명령·응급 의료만 예외.",
            "전기는 끊기기 전에 준비한다: LED 랜턴, 수동 라디오, 파워뱅크, 현금, 물.",
            "정보는 라디오로 받는다 — KBS 1라디오(서울 FM 97.3 / AM 711). 휴대폰은 아낀다.",
            "물·식량 7일치를 집에 둔다: 1인 1일 물 3.8L, 2,000kcal.",
            "가족은 약속으로 움직인다: 하루 3번 확인, 밖이면 즉시 귀가, 역할은 미리 정한다."
        ],
        "progress": "답한 문항",
        "correct": "정답",
        "wrong": "오답 — 정답은",
        "why": "해설",
        "reset": "다시 풀기",
        "print": "인쇄",
        "linkPlaybook": "원문 『가족 행동명령서』 보기",
        "verdictGood": "숙달 — 가족에게 그대로 설명할 수 있다.",
        "verdictMid": "양호 — 틀린 절만 다시 읽으면 된다.",
        "verdictLow": "복습 필요 — 『가족 행동명령서』를 처음부터 다시 숙지하자.",
        "sectionScore": "이 절 점수",
        "hint": "질문은 위에서부터, 또는 아무 곳이나 누르면 된다. 답을 고르면 결과가 저장된다."
    },
    "en": {
        "kicker": "FAMILY ACTION ORDERS · CHECK QUIZ",
        "h1": "Is the plan<br>in your<br><em>bones?</em>",
        "lede": "Twenty-four questions check every section of the Family Action Orders. Pick an option and the answer with its reason appears at once; a mastery score closes the quiz.",
        "summaryTitle": "The plan in five lines",
        "summary": [
            "Stay in your own home. Leaving is only for fire, gas leak, flooding, an evacuation order or a medical emergency.",
            "Prepare power before it drops: LED lantern, hand-crank radio, charged power banks, cash, water.",
            "Get news from the radio — NOAA Weather Radio 162.4–162.55 MHz (US) or BBC Radio 4 LW 198 kHz (UK). Ration the phone.",
            "Keep seven days of water and food: 3.8 L water and 2,000 kcal per person per day.",
            "Move as a family by agreement: three check-ins a day, get home at once if out, roles assigned in advance."
        ],
        "progress": "answered",
        "correct": "Correct",
        "wrong": "Wrong — the answer is",
        "why": "Why",
        "reset": "Start over",
        "print": "Print",
        "linkPlaybook": "Read the full Family Action Orders",
        "verdictGood": "Mastered — you can explain it to the family as it is.",
        "verdictMid": "Good — re-read only the sections you missed.",
        "verdictLow": "Needs review — read the Family Action Orders again from the top.",
        "sectionScore": "section score",
        "hint": "Work top to bottom or start anywhere. Every answer is saved in this browser."
    },
    "zh": {
        "kicker": "家庭行动指令 · 检验问答",
        "h1": "行动指令<br>记住了<br><em>吗？</em>",
        "lede": "用 24 个问题检验《家庭行动指令》的每一节。选择选项后会立即显示答案与解释，最后给出掌握度评分。",
        "summaryTitle": "指令五句话",
        "summary": [
            "待在自己家里。只有火灾、燃气泄漏、洪水、撤离命令或急救才离开。",
            "停电之前就准备好：LED 提灯、手摇收音机、充满电的充电宝、现金、水。",
            "用收音机获取信息——中国之声（北京 FM 106.1 / AM 639）。手机省着用。",
            "家里备七天份的水和食物：每人每天水 3.8 升、热量 2,000 千卡。",
            "家人按约定行动：每天三次报平安，在外立即回家，角色预先定好。"
        ],
        "progress": "已答",
        "correct": "正确",
        "wrong": "错误 — 正确答案是",
        "why": "解释",
        "reset": "重新作答",
        "print": "打印",
        "linkPlaybook": "查看原《家庭行动指令》",
        "verdictGood": "掌握 — 能原样向家人说明。",
        "verdictMid": "良好 — 只重读答错的节即可。",
        "verdictLow": "需要复习 — 从头再读一遍《家庭行动指令》。",
        "sectionScore": "本节得分",
        "hint": "从上往下答，或从任意一题开始。每个作答都会保存在此浏览器中。"
    },
    "ja": {
        "kicker": "家族行動指針 · 点検クイズ",
        "h1": "指針は<br>身に<br><em>ついたか</em>",
        "lede": "『家族行動指針』のすべての節を24問で点検します。選択肢を選ぶとすぐに正解と解説が出て、最後に習熟度スコアが表示されます。",
        "summaryTitle": "指針の五か条",
        "summary": [
            "自分の家にとどまる。出るのは火災・ガス漏れ・浸水・避難命令・救急のときだけ。",
            "電気が落ちる前に準備する：LEDランタン、手回しラジオ、満充電のモバイルバッテリー、現金、水。",
            "情報はラジオから——NHKラジオ第1（東京 AM 594kHz）。スマホは節約する。",
            "水と食料は7日分：1人1日 水3.8L、2,000kcal。",
            "家族は約束で動く：1日3回の確認、外にいれば即帰宅、役割は事前に決める。"
        ],
        "progress": "回答済み",
        "correct": "正解",
        "wrong": "不正解 — 正解は",
        "why": "解説",
        "reset": "やり直す",
        "print": "印刷",
        "linkPlaybook": "原本の『家族行動指針』を見る",
        "verdictGood": "習熟 — そのまま家族に説明できる。",
        "verdictMid": "良好 — 間違えた節だけ読み直せば十分。",
        "verdictLow": "要復習 — 『家族行動指針』を最初から読み直そう。",
        "sectionScore": "この節の得点",
        "hint": "上から順に、またはどこからでも解けます。回答はこのブラウザーに保存されます。"
    }
}

CSS = r"""
:root{
  --paper:#f7f4ec; --paper2:#efeadd; --ink:#17160f; --ink2:#403d33; --ink3:#6c675a;
  --rule:#d9d2bf; --accent:#b23a12; --accent2:#1f5a4a; --card:#fbf9f2; --thead:#ece6d6;
  --ok:#2c6b3f; --okbg:#e7f0e6; --bad:#a02a1f; --badbg:#f6e3df;
}
:root[data-theme="dark"]{
  --paper:#16150f; --paper2:#1f1d15; --ink:#f2eee3; --ink2:#cfc9b8; --ink3:#9b9585;
  --rule:#3a372b; --accent:#e07a4a; --accent2:#7fc4ad; --card:#1b1912; --thead:#24221a;
  --ok:#84c98f; --okbg:#1c2a1f; --bad:#f08a7e; --badbg:#2e1b17; color-scheme:dark;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
html[lang="ja"] body,html[lang="zh"] body{word-break:normal;line-break:strict}
html[lang="ja"] .q-text,html[lang="ja"] .opt,html[lang="ja"] .fb,html[lang="zh"] .q-text,html[lang="zh"] .opt,html[lang="zh"] .fb{word-break:normal;overflow-wrap:anywhere}
body{margin:0;background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic","Hiragino Sans","PingFang SC",sans-serif;font-size:17px;line-height:1.72;word-break:keep-all;overflow-wrap:break-word}
@supports (text-wrap:pretty){p{text-wrap:pretty} h1,h2{text-wrap:balance}}
.wrap{max-width:920px;margin:0 auto;padding:0 28px}
a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px}
.topbar{border-bottom:1px solid var(--rule);font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12px;letter-spacing:.04em;color:var(--ink3)}
.topbar .wrap{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:44px;flex-wrap:wrap}
.topbar .right{display:flex;align-items:center;gap:10px}
.langs a{display:inline-block;padding:2px 7px;color:var(--ink3);text-decoration:none;border:1px solid transparent;border-radius:2px}
.langs a.on{color:var(--ink);border-color:var(--rule)}
.langs a:hover{color:var(--accent)}
.themebtn{width:30px;height:30px;border:1px solid var(--rule);border-radius:50%;background:transparent;cursor:pointer;position:relative;padding:0}
.themebtn .moon,.themebtn .sun{position:absolute;inset:0;margin:auto;border-radius:50%;transition:opacity .15s}
.themebtn .moon{width:12px;height:12px;box-shadow:inset 4px -3px 0 0 var(--ink)}
.themebtn .sun{width:9px;height:9px;background:var(--ink);box-shadow:0 0 0 2px var(--paper),0 0 0 3px var(--ink)}
:root[data-theme="light"] .themebtn .sun{opacity:0}
:root[data-theme="dark"] .themebtn .moon{opacity:0}
header.hero{padding-top:58px;padding-bottom:30px;border-bottom:1px solid var(--rule)}
.kicker{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:0 0 14px}
h1{font-family:Georgia,"Nanum Myeongjo","Batang",serif;font-weight:600;font-size:clamp(34px,5.4vw,58px);line-height:1.12;letter-spacing:-.03em;margin:0 0 18px}
h1 em{font-style:normal;color:var(--accent2)}
.lede{font-size:18px;color:var(--ink2);max-width:700px;margin:0 0 22px}
.summary{border:1px solid var(--rule);background:var(--card);padding:16px 20px;margin:18px 0 14px}
.summary h2{font-size:15px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.08em;color:var(--accent);margin:0 0 8px}
.summary ol{margin:0;padding-left:20px}
.summary li{font-size:14.5px;color:var(--ink2);margin-bottom:3px}
.hero-links{font-size:14px;color:var(--ink3)}
main{padding:26px 0 70px}
.scorebar{position:sticky;top:0;z-index:5;background:var(--paper);border-bottom:1px solid var(--rule);padding:10px 0;margin-bottom:24px;display:flex;align-items:center;gap:14px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12.5px;color:var(--ink3)}
.scorebar .bar{flex:1 1 140px;height:6px;background:var(--paper2);border:1px solid var(--rule)}
.scorebar .bar i{display:block;height:100%;width:0;background:var(--accent);transition:width .2s}
.scorebar b{color:var(--ink);font-variant-numeric:tabular-nums}
button.ghost{font:inherit;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12px;letter-spacing:.04em;padding:6px 12px;border:1px solid var(--rule);background:transparent;color:var(--ink2);cursor:pointer;border-radius:2px}
button.ghost:hover{border-color:var(--accent);color:var(--accent)}
h2.sec{font-family:Georgia,"Nanum Myeongjo","Batang",serif;font-weight:600;font-size:clamp(22px,2.6vw,28px);line-height:1.3;letter-spacing:-.02em;margin:46px 0 4px}
h2.sec .num{display:inline-block;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12.5px;letter-spacing:.08em;color:var(--accent);margin-right:10px;vertical-align:middle;font-weight:400}
.sec-meta{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11.5px;color:var(--ink3);margin:0 0 16px}
.q{border-top:1px solid var(--rule);padding:18px 0 6px}
.q+.q{border-top:1px dashed var(--rule)}
.q-head{display:flex;gap:10px;align-items:baseline}
.q-id{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12px;color:var(--accent);flex:0 0 auto;min-width:26px}
.q-text{font-weight:600;color:var(--ink);margin:0 0 10px;font-size:16.5px;line-height:1.55;word-break:keep-all}
.opts{display:grid;gap:6px;margin:0 0 8px;padding:0;border:0}
.opt{display:flex;gap:10px;align-items:flex-start;width:100%;text-align:left;font:inherit;font-size:15px;line-height:1.5;color:var(--ink2);background:var(--paper);border:1px solid var(--rule);border-radius:2px;padding:9px 12px;cursor:pointer;word-break:keep-all}
.opt:hover{border-color:var(--accent)}
.opt .mark{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12px;color:var(--ink3);flex:0 0 auto;min-width:16px;padding-top:1px}
.opt.correct{border-color:var(--ok);background:var(--okbg);color:var(--ink)}
.opt.correct .mark{color:var(--ok)}
.opt.wrong{border-color:var(--bad);background:var(--badbg);color:var(--ink)}
.opt.wrong .mark{color:var(--bad)}
.opt:disabled{cursor:default;opacity:1}
.fb{font-size:14.5px;line-height:1.55;margin:4px 0 12px;padding:9px 12px;border-left:3px solid var(--rule);background:var(--paper2);color:var(--ink2);display:none}
.fb.show{display:block}
.fb.ok{border-left-color:var(--ok)}
.fb.bad{border-left-color:var(--bad)}
.fb .tag{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11.5px;letter-spacing:.04em;margin-right:8px}
.fb.ok .tag{color:var(--ok)} .fb.bad .tag{color:var(--bad)}
.fb .why{display:block;margin-top:4px;color:var(--ink3);font-size:13.5px}
.fb .why b{color:var(--ink2);font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11.5px;letter-spacing:.05em;margin-right:6px;font-weight:400}
.fb .firstmark{display:block;margin-top:5px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11.5px;color:var(--ink3);letter-spacing:.02em}
.verdict{border:1px solid var(--rule);background:var(--card);padding:16px 20px;margin:30px 0 0;display:none}
.verdict.show{display:block}
.verdict h3{margin:0 0 4px;font-family:Georgia,"Nanum Myeongjo","Batang",serif;font-size:22px;letter-spacing:-.01em}
.verdict .pct{font-family:Georgia,"Nanum Myeongjo","Batang",serif;font-size:40px;color:var(--accent);font-variant-numeric:tabular-nums;line-height:1}
.verdict .vrow{display:flex;gap:18px;align-items:baseline;flex-wrap:wrap}
.verdict p{margin:6px 0 0;color:var(--ink2)}
footer{border-top:1px solid var(--rule);padding:22px 0 60px;font-size:13px;color:var(--ink3)}
.footlinks{display:block;margin-top:8px;line-height:1.9}
@media (min-width:721px){.footlinks{float:right;margin-top:0}}
@media (max-width:720px){
  .wrap{padding:0 18px}
  body{font-size:16px}
  header.hero{padding-top:38px;padding-bottom:22px}
  .topbar .wrap{padding:8px 0;gap:6px 12px}
  .topbar{font-size:11.5px}
  .langs a{padding:6px 8px}
  .themebtn{width:36px;height:36px}
  h2.sec{margin-top:34px}
  .scorebar{flex-wrap:wrap;gap:8px 10px;font-size:11.5px;padding:8px 0}
  .scorebar .bar{flex:1 1 100%;order:2}
  .scorebar #combotext{order:3}
  .scorebar button.ghost{min-height:38px;padding:7px 11px}
  .opt{padding:11px 12px;font-size:15.5px;min-height:44px}
  .q-text{font-size:16px}
  .verdict{padding:14px 16px}
  .verdict .pct{font-size:34px}
  .summary{padding:14px 16px}
  .gate input{min-width:0;width:100%}
  .board{padding:12px 12px}
  .lbtable{font-size:12.5px}
  .lbtable th,.lbtable td{padding:6px 6px}
  footer{padding:18px 0 44px}
  .footlinks a{display:inline-block;padding:4px 0}
  button.ghost{min-height:38px}
}
@media (max-width:420px){
  .wrap{padding:0 14px}
  h1{font-size:32px}
  .hero-links{font-size:13px}
}
@media (hover:none){
  .opt:hover{border-color:var(--rule)}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
@media print{
  .topbar,.scorebar,.hero-links,.verdict button,.fb .why{display:none!important}
  body{background:#fff;color:#000;font-size:11pt}
  .q{page-break-inside:avoid}
  a{color:#000;text-decoration:none}
  .opt{border-color:#bbb}
}
"""

JS = r"""
(function(){
  var D=window.QA, L=D.lang, KEY='family-qa.v1.'+L, mem={};
  function load(){try{return JSON.parse(localStorage.getItem(KEY))||{}}catch(e){return Object.assign({},mem)}}
  function save(s){try{localStorage.setItem(KEY,JSON.stringify(s))}catch(e){mem=s}}
  var st=load(), total=D.questions.length;
  var tbtn=document.querySelector('[data-theme-toggle]');
  if(tbtn)tbtn.addEventListener('click',function(ev){
    var r=document.documentElement,next=r.dataset.theme==='dark'?'light':'dark';
    if(ev.shiftKey){try{localStorage.removeItem('family-qa.theme')}catch(e){} r.dataset.theme=(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light';return;}
    r.dataset.theme=next;try{localStorage.setItem('family-qa.theme',next)}catch(e){}
  });
  var pbtn=document.getElementById('print');
  if(pbtn)pbtn.addEventListener('click',function(){window.print()});
  var main=document.getElementById('quiz'), groups=[];
  D.sections.forEach(function(sec,i){
    var h=document.createElement('h2'); h.className='sec'; h.id='sec'+i;
    h.innerHTML='<span class="num">'+('0'+(i+1)).slice(-2)+'</span>'+esc(sec.title);
    main.appendChild(h);
    var meta=document.createElement('p'); meta.className='sec-meta'; meta.dataset.meta=i; main.appendChild(meta);
    var list=D.questions.filter(function(q){return q.sec===i});
    groups.push({i:i, list:list, meta:meta});
    list.forEach(function(q){ main.appendChild(renderQ(q)); });
  });
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function renderQ(q){
    var d=document.createElement('div'); d.className='q'; d.id='qq-'+q.id; d.dataset.qid=q.id;
    var head=document.createElement('div'); head.className='q-head';
    head.innerHTML='<span class="q-id">'+q.id.replace('q','Q')+'</span>';
    var qt=document.createElement('p'); qt.className='q-text'; qt.textContent=q.q; head.appendChild(qt);
    d.appendChild(head);
    var opts=document.createElement('div'); opts.className='opts'; opts.setAttribute('role','group');
    q.opts.forEach(function(text,ix){
      var b=document.createElement('button'); b.type='button'; b.className='opt'; b.dataset.ix=ix;
      b.setAttribute('aria-pressed','false');
      b.innerHTML='<span class="mark">'+'ABCD'[ix]+'</span><span>'+esc(text)+'</span>';
      b.addEventListener('click',function(){ answer(q,b); });
      opts.appendChild(b);
    });
    d.appendChild(opts);
    var fb=document.createElement('div'); fb.className='fb'; d.appendChild(fb);
    return d;
  }
  function answer(q, btn){
    var cur=st[q.id];
    if(cur!==undefined) return;
    var ix=parseInt(btn.dataset.ix,10);
    st[q.id]=ix; save(st);
    paintQ(q);
    paintScore();
  }
  function paintQ(q){
    var cur=st[q.id]; if(cur===undefined) return;
    var d=document.getElementById('qq-'+q.id); if(!d) return;
    var ok=cur===q.a;
    d.querySelectorAll('.opt').forEach(function(b){
      var ix=parseInt(b.dataset.ix,10);
      b.disabled=false;
      b.classList.remove('correct','wrong');
      b.setAttribute('aria-pressed', ix===cur?'true':'false');
      if(ix===q.a) b.classList.add('correct');
      if(ix===cur && !ok) b.classList.add('wrong');
    });
    var fb=d.querySelector('.fb');
    fb.className='fb show '+(ok?'ok':'bad');
    fb.innerHTML='<span class="tag">'+(ok?esc(D.ui.correct):esc(D.ui.wrong)+' '+esc(q.opts[q.a]))+'</span><span class="why"><b>'+esc(D.ui.why)+'</b>'+esc(q.why)+'</span>';
  }
  function paintScore(){
    var answered=0, right=0;
    D.questions.forEach(function(q){ if(st[q.id]!==undefined){answered++; if(st[q.id]===q.a) right++;} });
    document.getElementById('ptext').textContent=answered+' / '+total;
    document.getElementById('ctext').textContent=D.ui.correct+' '+right;
    document.getElementById('pbar').style.width=(total?answered/total*100:0)+'%';
    groups.forEach(function(g){
      var n=0, r=0;
      g.list.forEach(function(q){ if(st[q.id]!==undefined){n++; if(st[q.id]===q.a) r++;} });
      g.meta.textContent=D.ui.sectionScore+' '+r+' / '+g.list.length;
    });
    var v=document.getElementById('verdict');
    if(answered===total){
      var pct=Math.round(right/total*100);
      var msg = pct>=90 ? D.ui.verdictGood : (pct>=70 ? D.ui.verdictMid : D.ui.verdictLow);
      v.classList.add('show');
      v.querySelector('.pct').textContent=pct+'%';
      v.querySelector('.vmsg').textContent=right+' / '+total+' · '+msg;
    } else {
      v.classList.remove('show');
    }
  }
  document.getElementById('reset').addEventListener('click',function(){
    st={}; save(st);
    D.questions.forEach(function(q){
      var d=document.getElementById('qq-'+q.id); if(!d) return;
      d.querySelectorAll('.opt').forEach(function(b){ b.disabled=false; b.classList.remove('correct','wrong'); b.setAttribute('aria-pressed','false'); });
      var fb=d.querySelector('.fb'); fb.className='fb'; fb.innerHTML='';
    });
    paintScore();
    window.scrollTo({top:0,behavior:'auto'});
  });
  D.questions.forEach(paintQ);
  paintScore();
  window.__QA={state:function(){return Object.assign({},st)}, total:total, lang:L};
})();
"""

# ---- additions (v2): gate, server stats, percentile hints, leaderboard chart, admin ----

UI2 = {
    "ko": {
        "comboLabel": "콤보", "comboBest": "최고 콤보 {n}", "hofTitle": "명예의 전당",
        "sigLabel": "가족 서명",
        "dailyLabel": "오늘의 도전", "groupCompare": "우리 가족 평균 {a} vs 전체 평균 {b} · 가족 {n}명 / 전체 {m}명",
        "groupEmpty": "아직 우리 가족 기록이 없습니다.",
        "pracBtn": "오답 복습", "pracTitle": "오답 복습 — 틀린 문제만 다시",
        "pracEmpty": "복습할 오답이 없습니다.", "pracDone": "복습 완료 — 복구!", "pracProgress": "{d} / {n}", "pracClose": "닫기",
        "tMaster": "만전 수호자", "tNear": "근접 만전",
        "tWater": "물·식량 달인", "tRadio": "라디오 장인", "tStory": "시나리오 탐험가",
        "tPlan": "준비 만전", "tGroup": "가족 대원",
        "badgesLabel": "배지", "titlesLabel": "칭호",
        "scenarioLabel": "정전 시나리오",
        "firstGraded": "채점(첫 선택): {v}",
        "firstRule": "채점은 각 문제를 처음 선택한 답으로 계산됩니다. 이후에 바꾼 답은 연습할 때만 쓰입니다.",
        "comboLine": "합계: 행동 점검 {a}/24 + 지침서 준비 점검 {b}/24 = {c}/{m} ({p}%)",
        "comboMissing": "지침서 09절 준비 점검을 먼저 완료하면 합산 판정이 나옵니다.", "comboLink": "지침서 열기 →",
        "worksheetLabel": "인쇄용 문제지", "quickLabel": "핵심 요약 (4개 언어)",
        "shareCard": "결과 카드 저장", "distTitle": "점수 분포",
        "distAvg": "평균 {a} / {t} · 응답자 {n}명", "distLbl": "만전 24|양호 20–23|부분 12–19|미흡 0–11",
        "growth": "첫 기록 {f}점 → 지금 {s}점",
        "groupLabel": "가족 코드 (선택)", "groupNote": "가족 코드 {g} 순위표만 표시 중",
        "groupSwitchAll": "전체 순위표", "groupSwitchMine": "내 그룹만",
        "consent": "입력한 이름·전화번호는 기록 저장과 공개 순위표 표시에만 쓰입니다. 삭제를 원하면 관리자에게 알려 주세요.",
        "wrongBtn": "오답만 보기", "wrongAll": "전체 보기", "wrongNone": "틀린 문제가 없습니다 — 모두 정답입니다.",
        "ratesTitle": "문항별 정답률 — 어려운 문제 TOP 5", "ratesEmpty": "아직 응답이 없어 정답률을 계산할 수 없습니다.",
        "gateTitle": "시작 전 등록",
        "gateNote": "이름과 전화번호는 기록 저장과 공개 순위표에 쓰입니다. 전화번호는 가운데가 가려져 공개됩니다.",
        "nameLabel": "이름", "phoneLabel": "전화번호 (숫자만)", "start": "등록하고 시작",
        "gateErr": "이름과 전화번호(7자리 이상)를 입력해 주세요.",
        "who": "응답자", "change": "변경",
        "hintRate": "이 문제 정답률 {r}%", "hintBeat": "상위 {p}% — 응답자의 {b}%를 앞섰습니다",
        "boardTitle": "참가자 점수 비교",
        "boardEmpty": "아직 기록이 없습니다. 첫 번째 기록을 남겨 보세요.",
        "rank": "순위", "name": "이름", "phone": "전화번호", "scoreCol": "점수", "when": "시각", "langCol": "언어",
        "maskedNote": "전화번호는 가운데가 가려진 채 공개됩니다.",
        "submitted": "기록됨 — 전체 {n}명 중 {r}위 · {b}%의 응답자를 앞섰습니다",
        "submitFail": "서버에 기록하지 못했습니다 — 인터넷 연결 또는 서비스 상태를 확인해 주세요.",
        "submitPending": "오프라인 또는 서버 연결 불가 — 이 기기에 저장해 두었고, 연결되면 자동으로 기록됩니다.",
        "submittedFirst": "기록됨 — 첫 응답자입니다",
        "adminLink": "관리자",
        "noteCount": "응답자 {n}명"
    },
    "en": {
        "comboLabel": "Combo", "comboBest": "Best combo {n}", "hofTitle": "Hall of fame",
        "sigLabel": "Family signatures",
        "dailyLabel": "Daily challenge", "groupCompare": "Family average {a} vs global average {b} · {n} in family / {m} overall",
        "groupEmpty": "No records for this family yet.",
        "pracBtn": "Review mistakes", "pracTitle": "Mistake review — retry the wrong ones",
        "pracEmpty": "No wrong answers to review.", "pracDone": "Review complete — recovered!", "pracProgress": "{d} / {n}", "pracClose": "Close",
        "tMaster": "Full-mastery keeper", "tNear": "Near-perfect",
        "tWater": "Water & food expert", "tRadio": "Radio master", "tStory": "Scenario explorer",
        "tPlan": "Readiness perfect", "tGroup": "Family member",
        "badgesLabel": "Badges", "titlesLabel": "Titles",
        "scenarioLabel": "Outage scenario",
        "firstGraded": "Graded (first choice): {v}",
        "firstRule": "Grading uses the first answer you chose for each question; later changes are for practice only.",
        "comboLine": "Combined: action quiz {a}/24 + playbook readiness {b}/24 = {c}/{m} ({p}%)",
        "comboMissing": "Complete the playbook section 09 readiness check first to see the combined verdict.", "comboLink": "Open the playbook →",
        "worksheetLabel": "Printable worksheet", "quickLabel": "Quick reference (4 languages)",
        "shareCard": "Save result card", "distTitle": "Score distribution",
        "distAvg": "Average {a} / {t} · {n} respondents", "distLbl": "Perfect 24|Good 20–23|Partial 12–19|Low 0–11",
        "growth": "First record {f} → now {s}",
        "groupLabel": "Family code (optional)", "groupNote": "Showing the leaderboard for family code {g}",
        "groupSwitchAll": "Global board", "groupSwitchMine": "My group only",
        "consent": "Your name and phone number are used only to store your result and show the public leaderboard. Ask an admin if you want them deleted.",
        "wrongBtn": "Wrong only", "wrongAll": "Show all", "wrongNone": "No wrong answers — all correct.",
        "ratesTitle": "Correct rate per question — 5 hardest", "ratesEmpty": "No responses yet, so rates are not available.",
        "gateTitle": "Register before you start",
        "gateNote": "Your name and phone number save your result and appear on the public leaderboard. The phone number is masked in public.",
        "nameLabel": "Name", "phoneLabel": "Phone (digits only)", "start": "Register and start",
        "gateErr": "Enter a name and a phone number of at least 7 digits.",
        "who": "Respondent", "change": "change",
        "hintRate": "Correct rate on this question: {r}%", "hintBeat": "Top {p}% — you beat {b}% of respondents",
        "boardTitle": "Participant scores",
        "boardEmpty": "No records yet. Be the first.",
        "rank": "Rank", "name": "Name", "phone": "Phone", "scoreCol": "Score", "when": "Time", "langCol": "Lang",
        "maskedNote": "Phone numbers are shown masked.",
        "submitted": "Recorded — rank {r} of {n} · you beat {b}% of respondents",
        "submitFail": "Could not record on the server — check the connection or service status.",
        "submitPending": "Offline or server unreachable — saved on this device and will be recorded automatically when the connection returns.",
        "submittedFirst": "Recorded — you are the first respondent",
        "adminLink": "Admin",
        "noteCount": "{n} respondents"
    },
    "zh": {
        "comboLabel": "连击", "comboBest": "最高连击 {n}", "hofTitle": "荣誉榜",
        "sigLabel": "家人签名",
        "dailyLabel": "每日挑战", "groupCompare": "本家庭平均 {a} · 全体平均 {b} · 家庭 {n} 人 / 全体 {m} 人",
        "groupEmpty": "这个家庭还没有记录。",
        "pracBtn": "错题复习", "pracTitle": "错题复习 — 只重做答错的题",
        "pracEmpty": "没有需要复习的错题。", "pracDone": "复习完成 — 已恢复！", "pracProgress": "{d} / {n}", "pracClose": "关闭",
        "tMaster": "万全守护者", "tNear": "接近满分",
        "tWater": "水粮达人", "tRadio": "收音机大师", "tStory": "情景探索者",
        "tPlan": "准备满分", "tGroup": "家庭成员",
        "badgesLabel": "徽章", "titlesLabel": "称号",
        "scenarioLabel": "停电情景",
        "firstGraded": "评分（首次选择）：{v}",
        "firstRule": "评分按每题第一次选择的答案计算，之后修改的答案仅用于练习。",
        "comboLine": "合计：行动检验 {a}/24 + 指南准备自检 {b}/24 = {c}/{m}（{p}%）",
        "comboMissing": "先完成指南第09节准备自检，即可看到合计判定。", "comboLink": "打开指南 →",
        "worksheetLabel": "打印用试卷", "quickLabel": "核心摘要（四种语言）",
        "shareCard": "保存成绩卡片", "distTitle": "分数分布",
        "distAvg": "平均 {a} / {t} · 共 {n} 人", "distLbl": "满分 24|良好 20–23|部分 12–19|不足 0–11",
        "growth": "首次记录 {f} 分 → 现在 {s} 分",
        "groupLabel": "家庭代码（可选）", "groupNote": "仅显示家庭代码 {g} 的排行榜",
        "groupSwitchAll": "全部排行榜", "groupSwitchMine": "只看我的组",
        "consent": "填写的姓名和电话号码仅用于保存答题记录和公开展示排行榜。如需删除，请联系管理员。",
        "wrongBtn": "只看错题", "wrongAll": "显示全部", "wrongNone": "没有错题 — 全部答对。",
        "ratesTitle": "每题正确率 — 最难 5 题", "ratesEmpty": "还没有作答记录，无法计算正确率。",
        "gateTitle": "开始前登记",
        "gateNote": "姓名和电话号码用于保存成绩并显示公开排行榜；电话号码公开时会打码。",
        "nameLabel": "姓名", "phoneLabel": "电话号码（仅数字）", "start": "登记并开始",
        "gateErr": "请输入姓名和至少 7 位数字的电话号码。",
        "who": "答题者", "change": "更改",
        "hintRate": "本题正确率 {r}%", "hintBeat": "超过 {b}% 的答题者 · 当前排名前 {p}%",
        "boardTitle": "参与者得分对比",
        "boardEmpty": "还没有记录，来留下第一条吧。",
        "rank": "排名", "name": "姓名", "phone": "电话", "scoreCol": "得分", "when": "时间", "langCol": "语言",
        "maskedNote": "电话号码公开时中间部分打码。",
        "submitted": "已记录 — 共 {n} 人，排名第 {r}，超过 {b}% 的答题者",
        "submitFail": "未能记录到服务器 — 请检查网络或服务状态。",
        "submitPending": "离线或无法连接服务器 — 已暂存在本设备，恢复连接后会自动提交记录。",
        "submittedFirst": "已记录 — 你是第一位答题者",
        "adminLink": "管理",
        "noteCount": "{n} 位答题者"
    },
    "ja": {
        "comboLabel": "コンボ", "comboBest": "最高コンボ {n}", "hofTitle": "殿堂",
        "sigLabel": "家族の署名",
        "dailyLabel": "今日の挑戦", "groupCompare": "家族平均 {a}・全体平均 {b}・家族 {n}人 / 全体 {m}人",
        "groupEmpty": "まだ家族の記録がありません。",
        "pracBtn": "間違い復習", "pracTitle": "間違い復習 — 間違えた問題だけ",
        "pracEmpty": "復習する間違いはありません。", "pracDone": "復習完了 — 回復！", "pracProgress": "{d} / {n}", "pracClose": "閉じる",
        "tMaster": "満点の守り手", "tNear": "あと一歩",
        "tWater": "水・食料マスター", "tRadio": "ラジオ名人", "tStory": "シナリオ探検家",
        "tPlan": "準備満点", "tGroup": "家族メンバー",
        "badgesLabel": "バッジ", "titlesLabel": "称号",
        "scenarioLabel": "停電シナリオ",
        "firstGraded": "採点（最初の選択）：{v}",
        "firstRule": "採点は各問題で最初に選んだ答えで計算します。後から変えた答えは練習用です。",
        "comboLine": "合計：行動点検 {a}/24 + 指針準備点検 {b}/24 = {c}/{m}（{p}%）",
        "comboMissing": "指針09節の準備点検を先に完了すると合計判定が出ます。", "comboLink": "指針を開く →",
        "worksheetLabel": "印刷用問題用紙", "quickLabel": "要点まとめ（4言語）",
        "shareCard": "結果カードを保存", "distTitle": "得点分布",
        "distAvg": "平均 {a} / {t} · 回答者 {n}人", "distLbl": "満点 24|良好 20–23|一部 12–19|不十分 0–11",
        "growth": "初回記録 {f}点 → 現在 {s}点",
        "groupLabel": "家族コード（任意）", "groupNote": "家族コード {g} の順位表のみ表示中",
        "groupSwitchAll": "全体の順位表", "groupSwitchMine": "自分のグループのみ",
        "consent": "入力した名前と電話番号は、記録の保存と公開順位表の表示にのみ使います。削除を希望する場合は管理者にご連絡ください。",
        "wrongBtn": "間違いのみ", "wrongAll": "すべて表示", "wrongNone": "間違いはありません — 全問正解です。",
        "ratesTitle": "問題別正答率 — 難問TOP5", "ratesEmpty": "まだ回答がないため正答率を計算できません。",
        "gateTitle": "開始前の登録",
        "gateNote": "名前と電話番号は記録の保存と公開順位表に使います。電話番号は公開時に一部伏せて表示します。",
        "nameLabel": "名前", "phoneLabel": "電話番号（数字のみ）", "start": "登録して開始",
        "gateErr": "名前と7桁以上の電話番号を入力してください。",
        "who": "回答者", "change": "変更",
        "hintRate": "この問題の正答率 {r}%", "hintBeat": "上位 {p}% — 回答者の {b}% を上回っています",
        "boardTitle": "参加者の得点比較",
        "boardEmpty": "まだ記録がありません。最初の一人になりましょう。",
        "rank": "順位", "name": "名前", "phone": "電話番号", "scoreCol": "得点", "when": "時刻", "langCol": "言語",
        "maskedNote": "電話番号は中央を伏せて公開します。",
        "submitted": "記録しました — {n}名中{r}位・回答者の{b}%を上回っています",
        "submitFail": "サーバーに記録できませんでした — 接続またはサービス状態を確認してください。",
        "submitPending": "オフラインまたはサーバーに接続できません — この端末に保存し、接続が戻ると自動で記録します。",
        "submittedFirst": "記録しました — 最初の回答者です",
        "adminLink": "管理",
        "noteCount": "回答者 {n}名"
    },
}

CSS += r"""
.gate{border:1px solid var(--rule);background:var(--card);padding:16px 18px;margin:0 0 18px}
.gate h2{font-size:13px;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.08em;color:var(--accent);margin:0 0 6px;font-weight:600}
.gate p{margin:0 0 10px;font-size:13.5px;color:var(--ink3);line-height:1.55}
.gate-row{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end}
.gate label{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11px;color:var(--ink3);letter-spacing:.05em}
.gate input{display:block;margin-top:3px;font:inherit;font-size:15px;padding:6px 9px;border:1px solid var(--rule);background:var(--paper);color:var(--ink);border-radius:2px;min-width:180px}
button.primary{background:var(--accent);border-color:var(--accent);color:#fff}
:root[data-theme="dark"] button.primary{color:#16150f}
.gate-err{color:var(--bad);font-size:13px;margin:8px 0 0;min-height:1em}
.who{font-size:13.5px;color:var(--ink3);margin:0 0 14px}
.who b{color:var(--ink)}
.who button{font:inherit;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11.5px;border:1px solid var(--rule);background:transparent;color:var(--ink3);cursor:pointer;padding:2px 8px;margin-left:8px}
.fb .hint{display:block;margin-top:5px;font-size:13px;color:var(--accent2);font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.board{margin:8px 0 0}
.chartwrap{overflow-x:auto;border:1px solid var(--rule);background:var(--card);padding:8px 6px;margin:10px 0 14px}
.chartwrap svg{display:block;min-width:520px}
table.lbtable{width:100%;border-collapse:collapse;font-size:13.5px}
table.lbtable th,table.lbtable td{padding:6px 8px;border-bottom:1px solid var(--rule);text-align:left}
table.lbtable thead th{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11px;letter-spacing:.05em;color:var(--ink3);font-weight:600}
table.lbtable tr.me td{color:var(--ink);font-weight:600}
.note-small{font-size:12.5px;color:var(--ink3);margin:6px 0 0}

.hofh{font-family:Georgia,"Nanum Myeongjo",serif;font-size:16px;margin:0 0 8px;color:var(--ink2)}
.hof{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:0 0 14px}
.hofcard{border:1px solid var(--rule);background:var(--card);padding:10px 12px;min-width:0}
.hofcard .rk{font-family:Georgia,"Nanum Myeongjo",serif;font-size:24px;color:var(--accent);line-height:1}
.hofcard .nm{font-weight:600;font-size:14px;margin-top:4px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.hofcard .sc{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;color:var(--ink3)}
@media (max-width:560px){.hof{grid-template-columns:1fr}}
.distbox{display:flex;gap:14px;align-items:flex-end;border:1px solid var(--rule);background:var(--card);padding:16px 16px 12px;font-size:12.5px}
.distcol{flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;min-width:0}
.distbar{width:100%;max-width:70px;background:var(--accent);min-height:2px}
.distnum{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;color:var(--ink2)}
.distlbl{color:var(--ink3);font-size:11.5px;text-align:center;line-height:1.3}
.distnote{font-size:12.5px;color:var(--ink3);margin:8px 0 0}
.ratebox{display:flex;flex-direction:column;gap:9px;border:1px solid var(--rule);background:var(--card);padding:14px 16px}
.raterow{display:grid;grid-template-columns:1fr 160px 42px;gap:10px;align-items:center;font-size:13px;color:var(--ink2)}
.raterow .rq{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.raterow .rbar{height:9px;background:var(--paper2);display:block}
.raterow .rbar i{display:block;height:9px;background:var(--accent)}
.raterow .rp{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11.5px;color:var(--ink3);text-align:right}
@media (max-width:640px){.raterow{grid-template-columns:1fr 90px 40px}}
"""

JS = r"""
(function(){
  var D=window.QA, L=D.lang, API=String(window.QA_API||'').replace(/\/+$/,'');
  var KEY='family-qa.answers', FKEY='family-qa.first', OLDKEY='family-qa.v1.'+L, PKEY='family-qa.profile', PEND='family-qa.pending', mem={};
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function load(){try{var raw=localStorage.getItem(KEY);
    if(raw===null){var ob=localStorage.getItem(OLDKEY); if(ob!==null){localStorage.setItem(KEY,ob); localStorage.removeItem(OLDKEY); return JSON.parse(ob)||{};}}
    return JSON.parse(raw)||{};}catch(e){return Object.assign({},mem)}}
  function save(s){try{localStorage.setItem(KEY,JSON.stringify(s))}catch(e){mem=s}}
  function loadFirst(){try{return JSON.parse(localStorage.getItem(FKEY))||{}}catch(e){return {}}}
  function saveFirst(s){try{localStorage.setItem(FKEY,JSON.stringify(s))}catch(e){}}
  function loadProfile(){try{var p=JSON.parse(localStorage.getItem(PKEY));if(p&&p.name&&p.phone)return p;}catch(e){} return null;}
  function saveProfile(p){try{localStorage.setItem(PKEY,JSON.stringify(p))}catch(e){}}
  function maskPhone(p){p=String(p||'').replace(/\D/g,'');if(p.length<=4)return '****';return p.slice(0,3)+'-****-'+p.slice(-4);}
  var st=load(), first=loadFirst(), profile=loadProfile(), stats=null, me=null, submitting=false, submittedFor='';
  D.questions.forEach(function(q){ if(first[q.id]===undefined && st[q.id]!==undefined){ first[q.id]=st[q.id]; } }); saveFirst(first);

  var tbtn=document.querySelector('[data-theme-toggle]');
  if(tbtn)tbtn.addEventListener('click',function(ev){
    var r=document.documentElement,next=r.dataset.theme==='dark'?'light':'dark';
    if(ev.shiftKey){try{localStorage.removeItem('family-qa.theme')}catch(e){} r.dataset.theme=(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light';return;}
    r.dataset.theme=next;try{localStorage.setItem('family-qa.theme',next)}catch(e){}
  });
  var pbtn=document.getElementById('print');
  if(pbtn)pbtn.addEventListener('click',function(){window.print()});
  document.querySelectorAll('.langs a').forEach(function(a){a.addEventListener('click',function(){try{localStorage.setItem('family-qa.lang',a.getAttribute('data-l')||L)}catch(e){}})});

  var main=document.getElementById('quiz'), groups=[];
  D.sections.forEach(function(sec,i){
    var h=document.createElement('h2'); h.className='sec'; h.id='sec'+i;
    h.innerHTML='<span class="num">'+('0'+(i+1)).slice(-2)+'</span>'+esc(sec.title);
    main.appendChild(h);
    var meta=document.createElement('p'); meta.className='sec-meta'; main.appendChild(meta);
    var list=D.questions.filter(function(q){return q.sec===i});
    groups.push({i:i, list:list, meta:meta});
    list.forEach(function(q){ main.appendChild(renderQ(q)); });
  });

  function renderQ(q){
    var d=document.createElement('div'); d.className='q'; d.id='qq-'+q.id; d.dataset.qid=q.id;
    var head=document.createElement('div'); head.className='q-head';
    head.innerHTML='<span class="q-id">'+q.id.replace('q','Q')+'</span>';
    var qt=document.createElement('p'); qt.className='q-text'; qt.textContent=q.q; head.appendChild(qt);
    d.appendChild(head);
    var opts=document.createElement('div'); opts.className='opts'; opts.setAttribute('role','group');
    q.opts.forEach(function(text,ix){
      var b=document.createElement('button'); b.type='button'; b.className='opt'; b.dataset.ix=ix;
      b.setAttribute('aria-pressed','false');
      b.innerHTML='<span class="mark">'+'ABCD'[ix]+'</span><span>'+esc(text)+'</span>';
      b.addEventListener('click',function(){ answer(q,b); });
      opts.appendChild(b);
    });
    d.appendChild(opts);
    var fb=document.createElement('div'); fb.className='fb'; d.appendChild(fb);
    return d;
  }

  function answer(q, btn){
    if(!profile){ var g=document.getElementById('gate'); if(g)g.scrollIntoView({behavior:'smooth',block:'center'}); setGateErr(D.ui.gateErr); return; }
    var ix=parseInt(btn.dataset.ix,10);
    if(st[q.id]===ix) return;
    st[q.id]=ix; save(st);
    if(first[q.id]===undefined){ first[q.id]=ix; saveFirst(first); }
    paintQ(q, true);
    paintScore();
    if(ix===q.a) hintFor(q);
    maybeSubmit();
  }

  function hintFor(q){
    var d=document.getElementById('qq-'+q.id); if(!d) return;
    var fb=d.querySelector('.fb');
    var rateTxt='', beatTxt='';
    function paint(){ var p=[]; if(rateTxt)p.push(rateTxt); if(beatTxt)p.push(beatTxt); paintHint(fb,p); }
    function useStats(s){
      stats=s;
      var pq=((s&&s.perQuestion)||[]).filter(function(x){return x.id===q.id})[0];
      if(pq&&pq.n>0){ rateTxt=D.ui.hintRate.replace('{r}',pq.rate); paint(); }
    }
    if(stats) useStats(stats);
    else if(API){ fetch(API+'/api/stats').then(function(r){return r.json()}).then(useStats).catch(function(){}); }
    if(API){
      fetch(API+'/api/percentile?score='+scoreNow()).then(function(r){return r.json()}).then(function(p){
        if(p&&p.count>1){
          beatTxt=D.ui.hintBeat.replace('{p}',p.rank>1?Math.round(100*p.rank/p.count):1).replace('{b}',p.beat);
          paint();
        }
      }).catch(function(){});
    }
  }
  function paintHint(fb,parts){
    if(!fb||!parts.length) return;
    var h=fb.querySelector('.hint');
    if(!h){ h=document.createElement('span'); h.className='hint'; fb.appendChild(h); }
    h.textContent=parts.join(' · ');
  }

  function paintQ(q){
    var cur=st[q.id]; if(cur===undefined) return;
    var d=document.getElementById('qq-'+q.id); if(!d) return;
    var ok=cur===q.a;
    d.querySelectorAll('.opt').forEach(function(b){
      var ix=parseInt(b.dataset.ix,10);
      b.disabled=false;
      b.classList.remove('correct','wrong');
      b.setAttribute('aria-pressed', ix===cur?'true':'false');
      if(ix===q.a) b.classList.add('correct');
      if(ix===cur && !ok) b.classList.add('wrong');
    });
    d.classList.toggle('ok', ok); d.classList.toggle('bad', !ok);
    var fb=d.querySelector('.fb');
    fb.className='fb show '+(ok?'ok':'bad');
    if(wonly) applyWrongOnly();
    fb.innerHTML='<span class="tag">'+(ok?esc(D.ui.correct):esc(D.ui.wrong)+' '+esc(q.opts[q.a]))+'</span><span class="why"><b>'+esc(D.ui.why)+'</b>'+esc(q.why)+'</span>';
    if(first[q.id]!==undefined && first[q.id]!==cur){ var fm=document.createElement('span'); fm.className='firstmark'; fm.textContent=D.ui.firstGraded.replace('{v}', first[q.id]===q.a?D.ui.correct:D.ui.wrong); fb.appendChild(fm); }
  }

  function scoreNow(){
    var r=0;
    D.questions.forEach(function(q){ if(first[q.id]===q.a) r++; });
    return r;
  }

  function paintScore(){
    var answered=0, right=0;
    D.questions.forEach(function(q){ if(st[q.id]!==undefined){answered++; if(first[q.id]===q.a) right++;} });
    document.getElementById('ptext').textContent=answered+' / '+D.questions.length;
    document.getElementById('ctext').textContent=D.ui.correct+' '+right;
    document.getElementById('pbar').style.width=(D.questions.length?answered/D.questions.length*100:0)+'%';
    groups.forEach(function(g){
      var n=0, r=0;
      g.list.forEach(function(q){ if(st[q.id]!==undefined){n++; if(st[q.id]===q.a) r++;} });
      g.meta.textContent=D.ui.sectionScore+' '+r+' / '+g.list.length;
    });
    var cbx=document.getElementById('combotext');
    if(cbx){
      var curc=0, bestc=0;
      D.questions.forEach(function(q){ if(first[q.id]===undefined) return; if(first[q.id]===q.a){ curc++; if(curc>bestc) bestc=curc; } else curc=0; });
      try{ var stc=JSON.parse(localStorage.getItem('family-qa.combo')||'{}'); if(bestc>(stc.best||0)){ stc.best=bestc; localStorage.setItem('family-qa.combo', JSON.stringify(stc)); } if((stc.best||0)>bestc) bestc=stc.best; }catch(e){}
      cbx.textContent = (curc>=2 ? D.ui.comboLabel+' '+curc : '') + (bestc>=3 ? (curc>=2?' · ':'')+D.ui.comboBest.replace('{n}',bestc) : '');
    }
    var v=document.getElementById('verdict');
    if(answered===D.questions.length){
      var pct=Math.round(right/D.questions.length*100);
      var msg = pct>=90 ? D.ui.verdictGood : (pct>=70 ? D.ui.verdictMid : D.ui.verdictLow);
      v.classList.add('show');
      v.querySelector('.pct').textContent=pct+'%';
      v.querySelector('.vmsg').textContent=right+' / '+D.questions.length+' · '+msg;
      v.querySelector('.vnote').textContent=D.verdictNote;
      var tl=document.getElementById('titles');
      if(tl){
        var tt=[];
        if(right===D.questions.length) tt.push(D.ui.tMaster);
        else if(right/D.questions.length>=0.9) tt.push(D.ui.tNear);
        function secAll(sec){var qs=D.questions.filter(function(q){return q.sec===sec;}); return qs.length>0 && qs.every(function(q){return first[q.id]===q.a;});}
        if(secAll(3)) tt.push(D.ui.tWater);
        if(secAll(2)) tt.push(D.ui.tRadio);
        try{ if((JSON.parse(localStorage.getItem('family-qa.scenario.endings'))||[]).length>=3) tt.push(D.ui.tStory); }catch(e){}
        try{ var pl=JSON.parse(localStorage.getItem('family-plan.v2')||'{}'); var pn=0, ps=0; for(var k in pl){ if(/^q\d+$/.test(k)){ pn++; var oi=parseInt(pl[k],10); if(oi>=0&&oi<=2) ps+=2-oi; } } if(pn>=12 && ps===24) tt.push(D.ui.tPlan); }catch(e){}
        if(profile&&profile.group) tt.push(D.ui.tGroup);
        tl.textContent = tt.length ? (D.ui.titlesLabel+': '+tt.join(' · ')) : '';
      }
      var cb=document.getElementById('combo');
      if(cb){
        var ps=null;
        try{ var raw=localStorage.getItem('family-plan.v2'); if(raw){ var o=JSON.parse(raw); var n=0,sum=0; for(var k in o){ if(/^q\d+$/.test(k)){ n++; var oi=parseInt(o[k],10); if(oi>=0&&oi<=2) sum+=2-oi; } } ps={n:n,score:sum}; } }catch(e){}
        if(ps&&ps.n>=12){
          var tot45=right+ps.score, mx45=24+24, p45=Math.round(tot45/mx45*100);
          cb.textContent=D.ui.comboLine.replace('{a}',right).replace('{b}',ps.score).replace('{c}',tot45).replace('{m}',mx45).replace('{p}',p45);
        } else {
          cb.innerHTML=esc(D.ui.comboMissing)+' <a href="https://dogebi.github.io/family-ai-blackout-plan/#s9">'+esc(D.ui.comboLink)+'</a>';
        }
      }
    } else v.classList.remove('show');
  }

  /* ---- wrong-only mode + per-question rates ---- */
  var wonly=false, wbtn=document.getElementById('wrongbtn');
  function applyWrongOnly(){
    document.body.classList.toggle('wrongonly', wonly);
    groups.forEach(function(g){
      var hideAll = wonly && g.list.every(function(q){ return first[q.id]!==undefined && first[q.id]===q.a; });
      g.list.forEach(function(q){
        var d=document.getElementById('qq-'+q.id); if(!d) return;
        d.style.display = (wonly && first[q.id]!==undefined && first[q.id]===q.a) ? 'none' : '';
      });
      var h=document.getElementById('sec'+g.i);
      if(h) h.style.display = hideAll ? 'none' : '';
      if(g.meta) g.meta.style.display = hideAll ? 'none' : '';
    });
    if(wbtn) wbtn.textContent = wonly ? D.ui.wrongAll : D.ui.wrongBtn;
    var box=document.getElementById('rates');
    if(wonly && !D.questions.some(function(q){ return first[q.id]!==undefined && first[q.id]!==q.a; }) && box){
      var w=document.getElementById('wrongnote');
      var sb=document.getElementById('scorebar');
      if(!w){ w=document.createElement('p'); w.id='wrongnote'; w.className='note-small'; if(sb&&sb.parentNode) sb.parentNode.insertBefore(w, sb.nextSibling); }
      w.textContent=D.ui.wrongNone;
    } else { var w2=document.getElementById('wrongnote'); if(w2) w2.remove(); }
  }
  if(wbtn) wbtn.addEventListener('click', function(){ wonly=!wonly; applyWrongOnly(); });
  function renderRates(){
    var box=document.getElementById('rates'); if(!box) return;
    var pq=(stats&&stats.perQuestion)||[];
    var rows=pq.filter(function(x){return x.n>0;}).map(function(x){
      var q=D.questions.filter(function(y){return y.id===x.id})[0];
      return {id:x.id, rate:x.rate, text:q?q.q:''};
    }).sort(function(a,b){return a.rate-b.rate || (a.id<b.id?-1:1);}).slice(0,5);
    if(!rows.length){ box.innerHTML='<p class="note-small">'+esc(D.ui.ratesEmpty)+'</p>'; return; }
    var t='<div class="ratebox">';
    rows.forEach(function(r){
      t+='<a class="raterow" href="#qq-'+r.id+'" style="text-decoration:none"><span class="rq">'+esc(r.id.replace('q','Q')+' · '+r.text)+'</span><span class="rbar"><i style="width:'+r.rate+'%"></i></span><b class="rp">'+r.rate+'%</b></a>';
    });
    box.innerHTML=t+'</div>';
  }

  function renderDist(){
    var box=document.getElementById('dist'); if(!box) return;
    var b=(stats&&stats.buckets)||[]; var n=(stats&&stats.count)||0;
    if(!n){ box.innerHTML='<p class="note-small">'+esc(D.ui.ratesEmpty)+'</p>'; return; }
    var labels=D.ui.distLbl.split('|'); var mx=Math.max.apply(null,b.concat([1]));
    var t='<div><div class="distbox">';
    for(var k=0;k<4;k++){
      var h=Math.max(2,Math.round((b[k]||0)/mx*120));
      t+='<div class="distcol"><span class="distnum">'+(b[k]||0)+'</span><span class="distbar" style="height:'+h+'px"></span><span class="distlbl">'+esc(labels[k]||'')+'</span></div>';
    }
    t+='</div><p class="distnote">'+esc(D.ui.distAvg.replace('{a}',stats.avg).replace('{t}',stats.total).replace('{n}',n))+'</p></div>';
    box.innerHTML=t;
  }
  function drawCard(){
    var c=document.createElement('canvas'); c.width=900; c.height=560;
    var x=c.getContext('2d');
    x.fillStyle='#f7f4ec'; x.fillRect(0,0,900,560);
    x.strokeStyle='#d9d2bf'; x.lineWidth=2; x.strokeRect(28,28,844,504);
    x.fillStyle='#17160f'; x.font='600 26px Georgia, "Nanum Myeongjo", serif';
    x.fillText(document.title.replace(/^\uD83D\uDC34\s*/,''), 60, 92);
    var pct=document.querySelector('#verdict .pct').textContent||'0%';
    x.fillStyle='#b23a12'; x.font='700 150px Georgia, "Nanum Myeongjo", serif';
    x.fillText(pct, 56, 260);
    var vmsg=document.querySelector('#verdict .vmsg').textContent||'';
    x.fillStyle='#17160f'; x.font='500 30px -apple-system, "Segoe UI", sans-serif';
    x.fillText(vmsg, 380, 200);
    var sub=(document.querySelector('#verdict .verdict-sub')||{}).textContent||'';
    x.fillStyle='#403d33'; x.font='22px -apple-system, "Segoe UI", sans-serif';
    wrapText(x, sub, 380, 246, 460, 30);
    if(profile){
      x.fillStyle='#6c675a'; x.font='24px -apple-system, "Segoe UI", sans-serif';
      x.fillText(profile.name + ' · ' + maskPhone(profile.phone) + (profile.group?(' · ['+profile.group+']'):''), 60, 420);
    }
    x.fillStyle='#6c675a'; x.font='20px ui-monospace, Menlo, Consolas, monospace';
    x.fillText('dogebi.github.io/family-ai-blackout-qa', 60, 480);
    x.fillStyle='#b23a12'; x.fillRect(60, 440, 120, 4);
    c.toBlob(function(blob){
      var a=document.createElement('a'); a.href=URL.createObjectURL(blob); a.download='family-qa-result.png'; a.click();
    });
  }
  function wrapText(ctx, text, x0, y0, maxW, lh){
    var words=String(text).split(' ');
    var line='';
    for(var i=0;i<words.length;i++){
      var test=line?line+' '+words[i]:words[i];
      if(ctx.measureText(test).width>maxW && line){ ctx.fillText(line, x0, y0); line=words[i]; y0+=lh; }
      else line=test;
    }
    if(line) ctx.fillText(line, x0, y0);
  }
  var sbtn=document.getElementById('sharebtn');
  if(sbtn) sbtn.addEventListener('click', drawCard);

  /* ---- profile gate ---- */
  function setGateErr(t){ var e=document.getElementById('gerr'); if(e)e.textContent=t||''; }
  function applyProfile(){
    var gate=document.getElementById('gate'), who=document.getElementById('who');
    var opts=document.querySelectorAll('.opt');
    if(profile){
      if(gate)gate.style.display='none';
      if(who){who.style.display='block'; who.innerHTML='<span>'+esc(D.ui.who)+': <b>'+esc(profile.name)+'</b> · '+esc(maskPhone(profile.phone))+(profile.group?' · ['+esc(profile.group)+']':'')+'</span><button type="button" id="chg">'+esc(D.ui.change)+'</button>';}
      var chg=document.getElementById('chg');
      if(chg)chg.addEventListener('click',function(){ try{localStorage.removeItem(PKEY)}catch(e){} profile=null; if(pname)pname.value=''; if(pphone)pphone.value=''; if(pgroup)pgroup.value=''; applyProfile(); reloadBoard(); });
      opts.forEach(function(b){ b.disabled=false; });
    } else {
      if(gate)gate.style.display='block';
      if(who)who.style.display='none';
      document.querySelectorAll('.opt').forEach(function(b){ b.disabled=true; });
      document.querySelectorAll('.opt').forEach(function(b){ if(b.getAttribute('aria-pressed')==='true') b.disabled=true; });
    }
    D.questions.forEach(function(q){ if(st[q.id]!==undefined) paintQ(q); });
  }
  var pname=document.getElementById('pname'), pphone=document.getElementById('pphone'), pstart=document.getElementById('pstart'), pgroup=document.getElementById('pgroup');
  if(profile){ if(pname)pname.value=profile.name; if(pphone)pphone.value=profile.phone; if(pgroup)pgroup.value=profile.group||''; }
  try{ var ug=new URLSearchParams(location.search).get('group'); if(ug && pgroup && !pgroup.value){ pgroup.value=ug.replace(/[^A-Za-z0-9_-]/g,'').toUpperCase().slice(0,16); } }catch(e){}
  if(pstart)pstart.addEventListener('click',function(){
    var nm=(pname.value||'').replace(/\s+/g,' ').trim().slice(0,30), ph=(pphone.value||'').replace(/\D/g,'');
    if(!nm||ph.length<7||ph.length>15){ setGateErr(D.ui.gateErr); return; }
    var gp=((pgroup&&pgroup.value)||'').replace(/[^A-Za-z0-9_-]/g,'').toUpperCase().slice(0,16);
    setGateErr(''); profile={name:nm,phone:ph,group:gp}; saveProfile(profile); applyProfile(); reloadBoard();
    if(main)main.scrollIntoView({behavior:'smooth',block:'start'});
  });

  /* ---- submit + leaderboard ---- */
  function verdictSub(){
    var v=document.getElementById('verdict');
    var p=v.querySelector('.verdict-sub')||document.createElement('p'); p.className='verdict-sub';
    if(!p.parentNode) v.appendChild(p);
    return p;
  }
  function showResultMsg(res){
    var msg = res.count>1 ? D.ui.submitted.replace('{n}',res.count).replace('{r}',res.rank).replace('{b}',res.beat) : D.ui.submittedFirst;
    if(res.first_score!==undefined && res.first_score!==null && res.first_score!==res.score){ msg += ' · ' + D.ui.growth.replace('{f}',res.first_score).replace('{s}',res.score); }
    verdictSub().textContent = msg;
  }
  function postResult(pl){
    return fetch(API+'/api/result',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({lang:pl.lang,name:pl.name,phone:pl.phone,answers:pl.answers,group:pl.group||''})})
      .then(function(r){ if(!r.ok) throw new Error('http '+r.status); return r.json(); });
  }
  function hasPending(){var r='';try{r=localStorage.getItem(PEND)||''}catch(e){} return !!r;}
  function maybeSubmit(){
    if(hasPending()) return;
    var answered=0; D.questions.forEach(function(q){ if(st[q.id]!==undefined) answered++; });
    if(answered<D.questions.length||!profile||!API) return;
    var ans=D.questions.map(function(q){ return first[q.id]===undefined?-1:first[q.id]; });
    var sig=L+'|'+ans.join(',');
    if(submitting||submittedFor===sig) return;
    submitting=true; submittedFor=sig;
    postResult({lang:L,name:profile.name,phone:profile.phone,answers:ans,group:profile.group||''})
      .then(function(res){
        me=res; submitting=false;
        try{localStorage.removeItem(PEND)}catch(e){}
        showResultMsg(res);
        reloadBoard();
      })
      .catch(function(){ submitting=false; submittedFor='';
        try{localStorage.setItem(PEND,JSON.stringify({lang:L,name:profile.name,phone:profile.phone,answers:ans,group:profile.group||'',sig:sig}))}catch(e){}
        verdictSub().textContent=D.ui.submitPending;
      });
  }
  function flushPending(){
    if(!API) return;
    var raw=''; try{raw=localStorage.getItem(PEND)||''}catch(e){}
    if(!raw) return;
    var pl; try{pl=JSON.parse(raw)}catch(e){ try{localStorage.removeItem(PEND)}catch(x){} return; }
    if(!pl||!pl.name||!pl.phone||!pl.answers) return;
    postResult(pl).then(function(res){
      try{localStorage.removeItem(PEND)}catch(e){}
      if(pl.sig) submittedFor=pl.sig;
      me=res; showResultMsg(res); reloadBoard();
    }).catch(function(){});
  }
  window.addEventListener('online',flushPending);

  var grpMode=true, gbtn=document.getElementById('grpbtn');
  if(gbtn) gbtn.addEventListener('click', function(){ grpMode=!grpMode; reloadBoard(); });
  function reloadBoard(){
    if(!API) return;
    var g=(profile&&profile.group&&grpMode)?profile.group:'';
    fetch(API+'/api/leaderboard'+(g?'?group='+encodeURIComponent(g):'')).then(function(r){return r.json()}).then(function(d){ renderBoard(d); compareGroup(g,d); }).catch(function(){});
    fetch(API+'/api/stats').then(function(r){return r.json()}).then(function(s){ stats=s; renderRates(); renderDist(); }).catch(function(){});
  }

  function renderBoard(d){
    var box=document.getElementById('board'); if(!box) return;
    var rows=(d&&d.rows)||[];
    if(gbtn){
      if(profile&&profile.group){ gbtn.style.display=''; gbtn.textContent = grpMode ? D.ui.groupSwitchAll : D.ui.groupSwitchMine; }
      else gbtn.style.display='none';
    }
    var gnote='';
    if(d&&d.group) gnote='<p class="note-small">'+esc(D.ui.groupNote.replace('{g}',d.group))+'</p>';
    if(!rows.length){ box.innerHTML=gnote+'<p class="note-small">'+esc(D.ui.boardEmpty)+'</p>'; return; }
    var total=D.questions.length;
    var show=rows.slice(0,12);
    var mine=rows.filter(function(r){ return profile&&r.phone===maskPhone(profile.phone); })[0];
    if(mine&&show.indexOf(mine)<0){ show=show.concat([mine]); }
    var W=680, rowH=30, top=10, left=150, right=70;
    var H=top+show.length*rowH+8;
    var s='<svg viewBox="0 0 '+W+' '+H+'" width="100%" height="'+H+'" role="img" aria-label="'+esc(D.ui.boardTitle)+'">';
    show.forEach(function(r,i){
      var y=top+i*rowH;
      var isMe = mine && r.phone===mine.phone;
      var bw=Math.max(2,(r.score/total)*(W-left-right));
      s+='<text x="'+(left-8)+'" y="'+(y+17)+'" text-anchor="end" font-size="12.5" style="fill:'+(isMe?'var(--ink)':'var(--ink2)')+'">'+esc(String(r.name).slice(0,14))+'</text>';
      s+='<rect x="'+left+'" y="'+(y+4)+'" width="'+(W-left-right)+'" height="17" style="fill:var(--paper2)"/>';
      s+='<rect x="'+left+'" y="'+(y+4)+'" width="'+bw.toFixed(1)+'" height="17" style="fill:'+(isMe?'var(--accent)':'var(--ink3)')+'"/>';
      s+='<text x="'+(left+bw+6)+'" y="'+(y+17)+'" font-size="12" style="fill:var(--ink3)">'+r.score+'/'+total+'</text>';
    });
    s+='</svg>';
    var hof='<h3 class="hofh">'+esc(D.ui.hofTitle)+'</h3><div class="hof">';
    rows.slice(0,3).forEach(function(r,i){
      hof+='<div class="hofcard"><div class="rk">'+(i+1)+'</div><div class="nm">'+esc(r.name)+'</div><div class="sc">'+r.score+'/'+total+' ('+r.pct+'%)</div></div>';
    });
    hof+='</div>';
    var t=gnote+hof+'<div class="chartwrap">'+s+'</div>';
    t+='<div class="tablewrap"><table class="lbtable"><thead><tr><th>'+esc(D.ui.rank)+'</th><th>'+esc(D.ui.name)+'</th><th>'+esc(D.ui.phone)+'</th><th>'+esc(D.ui.scoreCol)+'</th><th>'+esc(D.ui.langCol)+'</th><th>'+esc(D.ui.when)+'</th></tr></thead><tbody>';
    rows.forEach(function(r){
      var isMe = mine && r.phone===mine.phone;
      t+='<tr class="'+(isMe?'me':'')+'"><td>'+r.rank+'</td><td>'+esc(r.name)+'</td><td>'+esc(r.phone)+'</td><td>'+r.score+'/'+total+' ('+r.pct+'%)</td><td>'+esc(r.lang)+'</td><td>'+esc(String(r.at||'').replace('T',' ').slice(5,16))+'</td></tr>';
    });
    t+='</tbody></table></div><p class="note-small">'+esc(D.ui.maskedNote)+' · '+esc(D.ui.noteCount.replace('{n}',d.count))+'</p>';
    box.innerHTML=t;
  }

  function avgOf(rows){ if(!rows||!rows.length) return 0; var s=0; rows.forEach(function(r){ s+=r.score; }); return Math.round(s/rows.length*10)/10; }
  function compareGroup(g,d){
    var el=document.getElementById('grpcompare'); if(!el) return;
    if(!g){ el.textContent=''; return; }
    fetch(API+'/api/leaderboard').then(function(r){return r.json()}).then(function(all){
      if(!((d&&d.rows)||[]).length){ el.textContent=D.ui.groupEmpty; return; }
      el.textContent=D.ui.groupCompare.replace('{a}',avgOf(d.rows)).replace('{b}',avgOf(all.rows)).replace('{n}',d.rows.length).replace('{m}',all.count||0);
    }).catch(function(){});
  }

  /* ---- mistake review (practice) ---- */
  var pbtn=document.getElementById('pracbtn'), pbox=document.getElementById('practice');
  function wrongList(){ return D.questions.filter(function(q){ return first[q.id]!==undefined && first[q.id]!==q.a; }); }
  function closePractice(){ if(pbox) pbox.innerHTML=''; if(pbtn) pbtn.textContent=D.ui.pracBtn; }
  function openPractice(){
    if(!pbox) return;
    var wl=wrongList();
    pbox.innerHTML='';
    var h=document.createElement('h2'); h.className='sec'; h.innerHTML='<span class="num">↺</span>'+esc(D.ui.pracTitle);
    pbox.appendChild(h);
    if(!wl.length){ var ne=document.createElement('p'); ne.className='note-small'; ne.textContent=D.ui.pracEmpty; pbox.appendChild(ne); }
    else {
      var solved=0, need=wl.length;
      var prog=document.createElement('span'); prog.className='note-small'; prog.id='pracprog'; prog.style.marginLeft='8px';
      h.appendChild(prog);
      function upd(){ prog.textContent=D.ui.pracProgress.replace('{d}',solved).replace('{n}',need); }
      upd();
      var note=document.createElement('p'); note.className='note-small'; note.textContent=D.ui.pracDone; note.style.display='none';
      var wrap=document.createElement('div');
      wl.forEach(function(q){
        var d=document.createElement('div'); d.className='q'; d.style.marginBottom='10px';
        var qt=document.createElement('p'); qt.className='q-text'; qt.textContent=q.q; d.appendChild(qt);
        var box=document.createElement('div'); box.className='opts'; d.appendChild(box);
        var fb=document.createElement('div'); fb.className='fb'; d.appendChild(fb);
        var done=false;
        q.opts.forEach(function(text,ix){
          var b=document.createElement('button'); b.type='button'; b.className='opt';
          b.innerHTML='<span class="mark">'+'ABCD'[ix]+'</span><span>'+esc(text)+'</span>';
          b.addEventListener('click', function(){
            if(done) return; done=true;
            var ok=ix===q.a;
            box.querySelectorAll('.opt').forEach(function(o,k){ o.classList.remove('wrong'); o.setAttribute('aria-pressed', k===ix?'true':'false'); if(k===q.a) o.classList.add('correct'); });
            if(!ok){ b.classList.add('wrong'); }
            fb.className='fb show '+(ok?'ok':'bad');
            fb.textContent=(ok?D.ui.correct+' · ':D.ui.wrong+' — '+q.opts[q.a]+' · ')+q.why;
            if(ok){ solved++; upd(); }
            if(solved>=need){ try{ localStorage.setItem('family-qa.practice.done', JSON.stringify({at:new Date().toISOString().slice(0,10)})); }catch(e){} note.style.display=''; }
          });
          box.appendChild(b);
        });
        wrap.appendChild(d);
      });
      pbox.appendChild(wrap); pbox.appendChild(note);
    }
    var cb=document.createElement('button'); cb.type='button'; cb.className='ghost'; cb.textContent=D.ui.pracClose;
    cb.addEventListener('click', closePractice);
    pbox.appendChild(cb);
    try{ pbox.scrollIntoView({behavior:'smooth',block:'start'}); }catch(e){}
  }
  if(pbtn) pbtn.addEventListener('click', openPractice);

  /* reset answers (keeps profile) */
  document.getElementById('reset').addEventListener('click',function(){
    st={}; save(st); first={}; saveFirst(first); submittedFor=''; me=null;
    D.questions.forEach(function(q){
      var d=document.getElementById('qq-'+q.id); if(!d) return;
      d.querySelectorAll('.opt').forEach(function(b){ b.disabled=false; b.classList.remove('correct','wrong'); b.setAttribute('aria-pressed','false'); });
      var fb=d.querySelector('.fb'); fb.className='fb'; fb.innerHTML='';
    });
    var v=document.getElementById('verdict'); var sub=v.querySelector('.verdict-sub'); if(sub)sub.remove();
    closePractice();
    paintScore(); applyProfile(); renderRates(); renderDist();
    window.scrollTo({top:0,behavior:'auto'});
  });

  /* boot */
  D.questions.forEach(function(q){ if(st[q.id]!==undefined) paintQ(q); });
  paintScore(); applyProfile(); renderRates(); renderDist();
  if(API){
    fetch(API+'/api/stats').then(function(r){return r.json()}).then(function(s){ stats=s; renderRates(); renderDist(); }).catch(function(){});
    reloadBoard();
    flushPending();
    maybeSubmit();
  }
  if('serviceWorker' in navigator && window.QA_SW){ try{navigator.serviceWorker.register(window.QA_SW).catch(function(){});}catch(e){} }
  window.__QA={state:function(){return Object.assign({},st)}, profile:function(){return profile?Object.assign({},profile):null}, total:D.questions.length, lang:L, api:API};
})();
"""


HTML_T = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f7f4ec" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#16150f" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var r=document.documentElement;var s=localStorage.getItem('family-qa.theme');if(s==='light'||s==='dark'){{r.dataset.theme=s;return;}}var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);r.dataset.theme=o?'dark':'light';}}catch(e){{}}}})();</script>
<link rel="alternate" hreflang="ko" href="https://dogebi.github.io/family-ai-blackout-qa/">
<link rel="alternate" hreflang="en" href="https://dogebi.github.io/family-ai-blackout-qa/en/">
<link rel="alternate" hreflang="zh" href="https://dogebi.github.io/family-ai-blackout-qa/zh/">
<link rel="alternate" hreflang="ja" href="https://dogebi.github.io/family-ai-blackout-qa/ja/">
<link rel="manifest" href="{manifestHref}">
<link rel="icon" type="image/png" sizes="192x192" href="{iconHref}">
<link rel="apple-touch-icon" href="{iconHref}">
{autolang}
<style>{css}</style>
</head>
<body>
<div class="topbar"><div class="wrap">
  <span>{kicker}</span>
  <span class="right">
    <span class="langs">{langs}</span>
    <button class="ghost" type="button" id="print">{print}</button>
    <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle theme"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
  </span>
</div></div>
<header class="hero wrap">
  <p class="kicker">{kicker2}</p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
  <div class="summary"><h2>{summaryTitle}</h2><ol>{summary}</ol></div>
  <p class="hero-links"><a href="{plan}">{linkPlaybook}</a></p>
</header>
<div class="wrap">
<div class="gate" id="gate">
  <h2>{gateTitle}</h2>
  <p>{gateNote}</p>
  <div class="gate-row">
    <label>{nameLabel}<input id="pname" maxlength="30" autocomplete="name"></label>
    <label>{phoneLabel}<input id="pphone" maxlength="20" inputmode="tel" autocomplete="tel"></label>
    <label>{groupLabel}<input id="pgroup" maxlength="16" autocomplete="off" placeholder="FAMILY"></label>
    <button class="ghost primary" type="button" id="pstart">{start}</button>
  </div>
  <p class="note-small" style="margin:8px 0 0">{consent}</p>
  <p class="gate-err" id="gerr" role="alert"></p>
</div>
<div class="who" id="who" style="display:none"></div>
<div class="scorebar" id="scorebar">
  <span>{progress}: <b id="ptext">0 / 24</b></span>
  <div class="bar"><i id="pbar"></i></div>
  <b id="ctext"></b>
  <span id="combotext" style="font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11.5px;color:var(--accent)"></span>
  <button class="ghost" type="button" id="wrongbtn">{wrongBtn}</button>
  <button class="ghost" type="button" id="reset">{reset}</button>
</div>
<p class="hero-links" style="margin:0 0 8px">{hint}</p>
<main id="quiz"></main>
<div class="verdict" id="verdict" aria-live="polite">
  <div class="vrow"><span class="pct">0%</span><h3 class="vmsg"></h3></div>
  <p class="vnote">{verdictNote}</p>
  <p class="titles" id="titles" style="margin:8px 0 0;font-size:14px;color:var(--ink2)"></p>
  <p class="combo" id="combo" style="font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;color:var(--ink2);margin:8px 0 0"></p>
  <p style="margin:10px 0 0"><button class="ghost" type="button" id="sharebtn">{shareCard}</button> <button class="ghost" type="button" id="pracbtn">{pracBtn}</button></p>
</div>
<div id="practice"></div>
<h2 class="sec" id="disth"><span class="num">▦</span>{distTitle}</h2>
<div class="board" id="dist"></div>
<h2 class="sec" id="rateh"><span class="num">％</span>{ratesTitle}</h2>
<div class="board" id="rates"></div>
<h2 class="sec" id="boardh"><span class="num">＋</span>{boardTitle}</h2>
<button class="ghost" type="button" id="grpbtn" style="display:none;margin:0 0 10px"></button>
<p class="note-small" id="grpcompare" style="margin:0 0 10px"></p>
<div class="board" id="board"></div>
</div>
<footer><div class="wrap">
  <span>{footerLeft}</span><br>
  <span>{footerRight}</span>
  <span class="footlinks"><a href="{wsHref}">{worksheetLabel}</a> · <a href="{quickHref}">{quickLabel}</a> · <a href="scenario.html">{scenarioLabel}</a> · <a href="daily.html">{dailyLabel}</a> · <a href="badges.html">{badgesLabel}</a> · <a href="{adminHref}">{adminLink}</a></span>
</div></footer>
<script>window.QA_SW="{swHref}";</script>
<script>window.QA_API=new URLSearchParams(location.search).get('api')||'{apiBase}';</script>
<script>window.QA={data};</script>
<script>{js}</script>
</body>
</html>
"""

TITLES = {
    "ko": ("가족 행동명령서 — 점검 퀴즈", "가족 행동명령서 24문항 점검 Q&A. 정전·단수·식량 위기 행동 지침을 한국어·영어·중국어·일본어로 확인한다."),
    "en": ("Family Action Orders — Check Quiz", "24-question Q&A check of the Family Action Orders: outage, water, food, radio, stages and family roles, in four languages."),
    "zh": ("家庭行动指令 — 检验问答", "《家庭行动指令》24 题问答检验：停电、用水、食物、收音机、阶段与家人分工，四种语言。"),
    "ja": ("家族行動指針 — 点検クイズ", "『家族行動指針』を24問で点検するQ&A。停電・断水・食料・ラジオ・段階・家族の役割を4言語で確認。"),
}
VERDICT_NOTE = {
    "ko": "90% 이상 숙달 · 70% 이상 양호 · 그 아래는 복습 필요. 다시 풀기로 초기화할 수 있다.",
    "en": "90% or more: mastered · 70% or more: good · below that: review again. Start over resets the answers.",
    "zh": "90% 以上为掌握 · 70% 以上为良好 · 其余需复习。可用“重新作答”清空。",
    "ja": "90%以上で習熟 · 70%以上で良好 · それ未満は復習。やり直すで初期化できる。",
}
FOOT = {
    "ko": ("가족 행동명령서 점검 퀴즈 · 2026.12.28 · 4개 언어", "원칙: 집에서, 1주일, 라디오로."),
    "en": ("Family Action Orders check quiz · 2026-12-28 · four languages", "Rule: at home, for a week, with the radio."),
    "zh": ("家庭行动指令检验问答 · 2026-12-28 · 四种语言", "原则：在家里，一周，用收音机。"),
    "ja": ("家族行動指針 点検クイズ · 2026-12-28 · 4言語", "原則：家で、一週間、ラジオで。"),
}
PLAYBOOK = {
    "ko": "https://dogebi.github.io/family-ai-blackout-plan/",
    "en": "https://dogebi.github.io/family-ai-blackout-plan/",
    "zh": "https://dogebi.github.io/family-ai-blackout-plan/",
    "ja": "https://dogebi.github.io/family-ai-blackout-plan/",
}

def lang_links(cur):
    out=[]
    for l in LANGS:
        href = "./" if l==cur else f"../{l}/" if l!=cur else "./"
        href = "./" if l == cur else f"../{l}/"
        if l == cur:
            href = "./"
        out.append(f'<a class="{"on" if l==cur else ""}" href="{href}">{LANG_LABEL[l]}</a>')
    return "".join(out)

API_BASE = "https://family.cijyun.com"

ADMIN_T = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>관리자 · Family Action Q&A</title>
<style>
:root{--paper:#f7f4ec;--paper2:#efeadd;--ink:#17160f;--ink2:#403d33;--ink3:#6c675a;--rule:#d9d2bf;--accent:#b23a12;--accent2:#1f5a4a;--card:#fbf9f2;--bad:#a02a1f}
body{margin:0;background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic",sans-serif;font-size:15px;line-height:1.6;word-break:keep-all}
.wrap{max-width:1080px;margin:0 auto;padding:24px 20px 60px}
h1{font-family:Georgia,"Nanum Myeongjo","Batang",serif;font-weight:600;font-size:28px;letter-spacing:-.02em;margin:0 0 4px}
.sub{color:var(--ink3);font-size:13px;margin:0 0 18px}
.card{border:1px solid var(--rule);background:var(--card);padding:14px 16px;margin:0 0 18px;display:flex;flex-wrap:wrap;gap:10px;align-items:flex-end}
label{display:block;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11px;color:var(--ink3);letter-spacing:.05em}
input{display:block;margin-top:3px;font:inherit;font-size:14px;padding:6px 9px;border:1px solid var(--rule);background:var(--paper);color:var(--ink);border-radius:2px;min-width:220px}
@media (max-width:720px){
  .wrap{padding:18px 14px 46px}
  h1{font-size:22px}
  input{width:100%;min-width:0;min-height:40px}
  button{min-height:40px}
  .tablewrap{border:1px solid var(--rule)}
  table{min-width:680px}
  .kpis{gap:10px 16px}
}
button{font:inherit;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;padding:7px 12px;border:1px solid var(--rule);background:transparent;color:var(--ink2);cursor:pointer;border-radius:2px}
button:hover{border-color:var(--accent);color:var(--accent)}
button.danger{border-color:var(--bad);color:var(--bad)}
.kpis{display:flex;gap:22px;flex-wrap:wrap;margin:0 0 14px;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;color:var(--ink3)}
.kpis b{color:var(--ink);font-size:16px;font-variant-numeric:tabular-nums}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--rule);vertical-align:top}
thead th{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11px;letter-spacing:.05em;color:var(--ink3)}
.tablewrap{overflow-x:auto}
.msg{font-size:13px;color:var(--ink3);min-height:1.4em;margin:4px 0 10px}
.msg.err{color:var(--bad)}
</style>
</head>
<body>
<div class="wrap">
<h1>관리자 · Family Action Q&A</h1>
<p class="sub">응답 기록 관리 — 목록/삭제/초기화/CSV 내보내기 · API: <code id="apibase"></code></p>
<div class="card" id="login">
  <div><label for="aid">관리자 ID</label><input id="aid" autocomplete="username"></div>
  <div><label for="apw">비밀번호</label><input id="apw" type="password" autocomplete="current-password"></div>
  <button type="button" id="loginBtn">로그인 (Log in)</button>
</div>
<div class="card" id="toolbar" style="display:none">
  <span id="whoami" class="whoami"></span>
  <button type="button" id="load">불러오기 (Load)</button>
  <button type="button" id="csv">CSV 내보내기</button>
  <button type="button" id="resetall" class="danger">전체 삭제 (Reset all)</button>
  <button type="button" id="logout">로그아웃</button>
</div>
<p class="msg" id="msg"></p>
<div class="kpis" id="kpis"></div>
<div id="arates" style="margin:0 0 14px;font-size:12.5px;color:var(--ink3)"></div>
<div class="tablewrap"><table id="tbl"><thead><tr>
  <th>ID</th><th>시각</th><th>이름</th><th>전화</th><th>그룹</th><th>언어</th><th>점수</th><th>답안</th><th></th>
</tr></thead><tbody></tbody></table></div>
</div>
<script>
(function(){
  var API=new URLSearchParams(location.search).get('api')||__API_BASE__;
  document.getElementById('apibase').textContent=API;
  var msg=document.getElementById('msg'), tb=document.querySelector('#tbl tbody'), kpis=document.getElementById('kpis');
  var aid=document.getElementById('aid'), apw=document.getElementById('apw');
  var loginBox=document.getElementById('login'), toolbar=document.getElementById('toolbar'), whoami=document.getElementById('whoami');
  var session='';
  try{session=sessionStorage.getItem('family-qa-admin-session')||'';}catch(e){}
  function setMsg(t,err){ msg.textContent=t||''; msg.className='msg'+(err?' err':''); }
  function hdr(){ return {'X-Admin-Token':session}; }
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function maskPhone(p){p=String(p||'').replace(/\\D/g,'');if(p.length<=4)return '****';return p.slice(0,3)+'-****-'+p.slice(-4);}
  var last=[];
  function showLogged(v){ loginBox.style.display=v?'none':'flex'; toolbar.style.display=v?'flex':'none'; }
  function load(){
    if(!session){ showLogged(false); setMsg('로그인이 필요합니다.',true); return; }
    setMsg('불러오는 중…');
    fetch(API+'/api/admin/results',{headers:hdr()}).then(function(r){
      if(r.status===401) throw new Error('로그인이 만료되었습니다. 다시 로그인하세요.');
      if(!r.ok) throw new Error('HTTP '+r.status);
      return r.json();
    }).then(function(d){
      last=d.rows||[];
      var n=last.length, avg=n?Math.round(last.reduce(function(a,r){return a+r.score},0)/n*10)/10:0;
      var perfect=last.filter(function(r){return r.score===r.total}).length;
      kpis.innerHTML='<span>응답 <b>'+n+'</b></span><span>평균 <b>'+avg+'</b> / '+__TOTAL__+'</span><span>만점 <b>'+perfect+'</b></span><span>새로고침 시각 <b>'+new Date().toLocaleTimeString()+'</b></span>';
      tb.innerHTML='';
      last.forEach(function(r){
        var tr=document.createElement('tr');
        tr.innerHTML='<td>'+r.id+'</td><td>'+esc(String(r.created_at).replace('T',' ').slice(0,16))+'</td><td>'+esc(r.name)+'</td><td><span class=\"ph\" data-full=\"'+esc(r.phone)+'\">'+esc(maskPhone(r.phone))+'</span> <button type=\"button\" data-ph=\"'+r.id+'\" title=\"전화번호 보기/숨기기\" style=\"padding:1px 6px\">보기</button></td><td>'+esc(r.group||'')+'</td><td>'+esc(r.lang)+'</td><td>'+r.score+'/'+r.total+'</td><td>'+esc((r.answers||[]).join(','))+'</td><td><button type=\"button\" data-del=\"'+r.id+'\" class=\"danger\">삭제</button></td>';
        tb.appendChild(tr);
      });
      setMsg('불러옴: '+n+'건');
      fetch(API+'/api/stats').then(function(r){return r.json()}).then(function(s){
        var pq=(s.perQuestion||[]).slice().sort(function(a,b){return a.rate-b.rate;}).slice(0,5);
        var h='<b style="font-family:ui-monospace,Menlo,Consolas,monospace;font-weight:400">문항별 정답률 TOP5</b><div style="display:flex;flex-direction:column;gap:4px;margin-top:5px">';
        pq.forEach(function(x){
          h+='<div style="display:grid;grid-template-columns:54px 1fr 40px;gap:8px;align-items:center"><span style="font-family:ui-monospace,Menlo,Consolas,monospace">'+esc(x.id.toUpperCase())+'</span><span style="display:block;height:8px;background:var(--paper2)"><i style="display:block;height:8px;width:'+x.rate+'%;background:var(--accent)"></i></span><b style="text-align:right;color:var(--ink)">'+x.rate+'%</b></div>';
        });
        document.getElementById('arates').innerHTML=(pq.length?h+'</div>':'응답이 없어 정답률이 없습니다.');
      }).catch(function(){});
    }).catch(function(e){
      if(/만료/.test(e.message)){ session=''; try{sessionStorage.removeItem('family-qa-admin-session')}catch(x){} showLogged(false); }
      setMsg('오류: '+e.message,true);
    });
  }
  function doLogin(){
    var id=(aid.value||'').trim(), pw=apw.value||'';
    if(!id||!pw){ setMsg('ID와 비밀번호를 입력하세요.',true); return; }
    setMsg('로그인 중…');
    fetch(API+'/api/admin/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:id,password:pw})})
      .then(function(r){
        if(r.status===401) throw new Error('ID 또는 비밀번호가 올바르지 않습니다.');
        if(r.status===429) throw new Error('시도가 너무 많습니다 — 1분 뒤 다시 시도하세요.');
        if(r.status===503) throw new Error('서버에 관리자 비밀번호가 설정되지 않았습니다.');
        if(!r.ok) throw new Error('HTTP '+r.status);
        return r.json();
      })
      .then(function(d){
        session=d.token; try{sessionStorage.setItem('family-qa-admin-session',session)}catch(e){}
        apw.value='';
        whoami.textContent='로그인: '+d.id;
        showLogged(true);
        setMsg('로그인 성공');
        load();
      })
      .catch(function(e){ setMsg('로그인 오류: '+e.message,true); });
  }
  document.getElementById('loginBtn').addEventListener('click',doLogin);
  apw.addEventListener('keydown',function(ev){ if(ev.key==='Enter') doLogin(); });
  aid.addEventListener('keydown',function(ev){ if(ev.key==='Enter') apw.focus(); });
  document.getElementById('load').addEventListener('click',load);
  document.getElementById('logout').addEventListener('click',function(){
    if(session){ fetch(API+'/api/admin/logout',{method:'POST',headers:hdr()}).catch(function(){}); }
    session=''; try{sessionStorage.removeItem('family-qa-admin-session')}catch(e){}
    last=[]; tb.innerHTML=''; kpis.innerHTML=''; showLogged(false); setMsg('로그아웃되었습니다.');
  });
  tb.addEventListener('click',function(ev){
    var pb=ev.target.closest('button[data-ph]');
    if(pb){
      var sp=pb.closest('tr').querySelector('.ph');
      if(sp){
        var full=sp.getAttribute('data-full')||'';
        if(sp.textContent===full){ sp.textContent=maskPhone(full); pb.textContent='보기'; }
        else { sp.textContent=full; pb.textContent='숨기기'; }
      }
      return;
    }
    var b=ev.target.closest('button[data-del]'); if(!b) return;
    if(!confirm('ID '+b.dataset.del+' 기록을 삭제할까요?')) return;
    fetch(API+'/api/admin/results/'+b.dataset.del,{method:'DELETE',headers:hdr()}).then(function(r){ if(!r.ok) throw new Error('HTTP '+r.status); return r.json(); }).then(function(){ setMsg('삭제됨: '+b.dataset.del); load(); }).catch(function(e){ setMsg('삭제 오류: '+e.message,true); });
  });
  document.getElementById('resetall').addEventListener('click',function(){
    if(!confirm('모든 응답 기록을 삭제합니다. 계속할까요?')) return;
    if(!confirm('정말로 전체 삭제? 되돌릴 수 없습니다.')) return;
    fetch(API+'/api/admin/reset',{method:'POST',headers:hdr()}).then(function(r){ if(!r.ok) throw new Error('HTTP '+r.status); return r.json(); }).then(function(d){ setMsg('전체 삭제됨: '+d.deleted+'건'); load(); }).catch(function(e){ setMsg('초기화 오류: '+e.message,true); });
  });
  document.getElementById('csv').addEventListener('click',function(){
    if(!last.length){ setMsg('먼저 불러오세요.',true); return; }
    var rows=[['id','created_at','name','phone','lang','score','total','answers']].concat(last.map(function(r){return [r.id,r.created_at,r.name,r.phone,r.lang,r.score,r.total,(r.answers||[]).join(' ')]}));
    var csv=rows.map(function(r){return r.map(function(c){ var s=String(c==null?'':c); return /[",\\n]/.test(s)?'"'+s.replace(/"/g,'""')+'"':s; }).join(',')}).join('\\n');
    var a=document.createElement('a'); a.href=URL.createObjectURL(new Blob(['\\ufeff'+csv],{type:'text/csv;charset=utf-8'})); a.download='family-qa-results.csv'; a.click();
  });
  if(session){ showLogged(true); whoami.textContent='세션 유지 중'; load(); } else showLogged(false);
})();
</script>
</body>
</html>
"""

AUTOLANG = """<script>(function(){try{var pref=localStorage.getItem('family-qa.lang');if(pref)return;var nav=((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase().slice(0,2);if(nav==='en'||nav==='zh'||nav==='ja'){localStorage.setItem('family-qa.lang',nav);location.replace(nav+'/'+location.search);}}catch(e){}})();</script>"""

SW_JS = """/* family-qa service worker */
const CACHE='family-qa-v6';
const ASSETS=['./','./en/','./zh/','./ja/','./worksheet.html','./en/worksheet.html','./zh/worksheet.html','./ja/worksheet.html','./quick.html','./scenario.html','./en/scenario.html','./zh/scenario.html','./ja/scenario.html','./daily.html','./en/daily.html','./zh/daily.html','./ja/daily.html','./badges.html','./en/badges.html','./zh/badges.html','./ja/badges.html','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png'];
self.addEventListener('install',function(e){e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(ASSETS);}).then(function(){return self.skipWaiting();}));});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k!==CACHE;}).map(function(k){return caches.delete(k);}));}).then(function(){return self.clients.claim();}));});
self.addEventListener('fetch',function(e){
  var req=e.request;
  if(req.method!=='GET') return;
  var url=new URL(req.url);
  if(url.origin!==self.location.origin) return;
  if(url.pathname.indexOf('/admin/')>=0) return;
  if(req.mode==='navigate'){
    e.respondWith(fetch(req).then(function(r){var cp=r.clone();caches.open(CACHE).then(function(c){c.put(req,cp);});return r;}).catch(function(){return caches.match(req).then(function(m){return m||caches.match('./');});}));
    return;
  }
  e.respondWith(caches.match(req).then(function(m){return m||fetch(req).then(function(r){var cp=r.clone();caches.open(CACHE).then(function(c){c.put(req,cp);});return r;});}));
});
"""

MANIFEST = {
    "name": "가족 행동명령서 — 점검 퀴즈",
    "short_name": "행동명령서",
    "description": "정전·단수·식량 위기 가족 행동명령서 24문항 점검 (ko/en/zh/ja)",
    "lang": "ko",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "background_color": "#f7f4ec",
    "theme_color": "#f7f4ec",
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
    ],
}

def write_pwa():
    icons = OUT / "icons"; icons.mkdir(parents=True, exist_ok=True)
    try:
        from PIL import Image, ImageDraw
        def draw(size):
            im = Image.new("RGB", (size, size), (247, 244, 236))
            d = ImageDraw.Draw(im)
            m = int(size * 0.07)
            d.rectangle([m, m, size - m, size - m], outline=(217, 210, 191), width=max(2, size // 110))
            pad = int(size * 0.20); lh = int(size * 0.075); gap = int(size * 0.065)
            y = pad
            for k, w in enumerate((0.60, 0.46, 0.54, 0.36)):
                bw = int((size - 2 * pad) * w)
                d.rectangle([pad, y, pad + bw, y + lh], fill=(23, 22, 15) if k < 2 else (108, 103, 90))
                y += lh + gap
            sq = int(size * 0.17)
            d.rectangle([size - pad - sq, pad, size - pad, pad + sq], fill=(178, 58, 18))
            return im
        big = draw(512)
        big.resize((512, 512)).save(icons / "icon-512.png")
        big.resize((192, 192)).save(icons / "icon-192.png")
        print("icons written")
    except Exception as e:
        print("icon generation skipped:", e)
    (OUT / "manifest.webmanifest").write_text(json.dumps(MANIFEST, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "sw.js").write_text(SW_JS, encoding="utf-8")
    print("pwa: manifest + sw")


WS_UI = {
    "ko": {"name": "이름", "date": "날짜", "instr": "지침서를 보지 않고 24문항을 풀고, 뒤의 정답·해설로 채점한다. 문항당 1점, 만점 24점.", "keyTitle": "정답과 해설", "answer": "정답", "print": "인쇄", "back": "← 퀴즈로", "sheet": "인쇄용 문제지", "sig": "가족 서명"},
    "en": {"name": "Name", "date": "Date", "instr": "Answer the 24 questions without the playbook, then grade with the answer key at the end. One point per question, 24 max.", "keyTitle": "Answer key", "answer": "Answer", "print": "Print", "back": "← Back to quiz", "sheet": "Printable worksheet", "sig": "Family signatures"},
    "zh": {"name": "姓名", "date": "日期", "instr": "不看指南完成 24 题，再用后面的答案与解析评分。每题 1 分，满分 24 分。", "keyTitle": "答案与解析", "answer": "答案", "print": "打印", "back": "← 返回测验", "sheet": "打印用试卷", "sig": "家人签名"},
    "ja": {"name": "名前", "date": "日付", "instr": "指針を見ずに24問を解き、末尾の解答・解説で採点する。1問1点、満点24点。", "keyTitle": "解答と解説", "answer": "正解", "print": "印刷", "back": "← クイズへ", "sheet": "印刷用問題用紙", "sig": "家族の署名"},
}

WS_T = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — {sheet}</title>
<style>
:root{{--paper:#fff;--ink:#111;--ink3:#555;--rule:#bbb;--accent:#b23a12}}
body{{margin:0;background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic","Hiragino Sans",sans-serif;font-size:13.5px;line-height:1.55}}
.wrap{{max-width:820px;margin:0 auto;padding:26px 22px 60px}}
h1{{font-family:Georgia,"Nanum Myeongjo",serif;font-size:24px;margin:0 0 6px;letter-spacing:-.01em}}
.meta{{font-size:13px;margin:12px 0 4px;color:var(--ink)}}
.instr{{font-size:12.5px;color:var(--ink3);margin:0 0 18px}}
h2{{font-family:Georgia,"Nanum Myeongjo",serif;font-size:16px;margin:22px 0 8px;border-bottom:1px solid var(--rule);padding-bottom:3px}}
.wq{{margin:0 0 11px;page-break-inside:avoid}}
.qq{{margin:0 0 3px;font-weight:600}}
.qq b{{font-family:ui-monospace,Menlo,Consolas,monospace;font-weight:600;margin-right:6px}}
.wo{{margin:0 0 1px 0;font-size:13px;color:#222}}
.wo b{{font-family:ui-monospace,Menlo,Consolas,monospace;font-weight:400;margin-right:5px}}
.key{{page-break-before:always}}
.kp{{margin:0 0 7px;font-size:12.5px;page-break-inside:avoid}}
.kp b{{font-family:ui-monospace,Menlo,Consolas,monospace}}
.noprint{{margin:0 0 14px}}
.noprint button{{font:inherit;font-size:12px;padding:6px 11px;border:1px solid var(--rule);background:transparent;cursor:pointer}}
a{{color:var(--accent)}}
@media print{{.noprint{{display:none!important}} body{{font-size:10.5pt}} .wrap{{max-width:none;padding:0}}}}
</style>
</head>
<body>
<div class="wrap">
<p class="noprint"><a href="{backHref}">{back}</a> · <button type="button" onclick="window.print()">{printBtn}</button></p>
<h1>{title} — {sheet}</h1>
<p class="meta">{name}: ____________________ &nbsp;&nbsp; {date}: ____________________</p>
<p class="meta">{sig}: ____________________ &nbsp; ____________________ &nbsp; ____________________</p>
<p class="instr">{instr}</p>
{questions}
<h2 class="key">{keyTitle}</h2>
{key}
</div>
</body>
</html>
"""


def write_worksheets():
    for lang in LANGS:
        w = WS_UI[lang]
        out = []
        for i in range(len(SECTIONS)):
            out.append(f"<h2>{('0'+(str(i+1)))[-2:]} {html.escape(SECTIONS[i][lang])}</h2>")
            for q in [x for x in Q if x["sec"] == i]:
                opts = "".join(
                    f'<div class="wo"><b>{"ABCD"[k]}.</b>{html.escape(o[lang])}</div>'
                    for k, o in enumerate(q["opts"]))
                out.append(f'<div class="wq"><p class="qq"><b>{q["id"].replace("q","Q")}</b>{html.escape(q["q"][lang])}</p>{opts}</div>')
        keys = []
        for q in Q:
            keys.append(
                f'<p class="kp"><b>{q["id"].replace("q","Q")} {html.escape(w["answer"])} {"ABCD"[q["a"]]}</b> — {html.escape(q["why"][lang])}</p>')
        back = "../" if lang != "ko" else "./"
        page = WS_T.format(
            lang=lang, title=html.escape(TITLES[lang][0]), sheet=html.escape(w["sheet"]),
            backHref=back, back=html.escape(w["back"]), printBtn=html.escape(w["print"]),
            name=html.escape(w["name"]), date=html.escape(w["date"]), instr=html.escape(w["instr"]),
            sig=html.escape(w.get("sig", "가족 서명")),
            questions="\n".join(out), keyTitle=html.escape(w["keyTitle"]), key="\n".join(keys))
        dest = OUT / ("worksheet.html" if lang == "ko" else f"{lang}/worksheet.html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
    print("worksheets written")


QUICK_SECTIONS = [
    ("ko", "한국어", [
        ("원칙", "집에서, 1주일, 라디오로."),
        ("단계 전환 (브레이크 스톤)", "뉴스 2건 + 현실 신호 1건이 같은 방향이면 단계 전환. 신호를 본 뒤 8시간 안에 실행한다. 감정이 아니라 미리 정한 신호로 판단."),
        ("정전", "엘리베이터 타지 말고 계단. 냉장고는 열지 않는다. 촛불 대신 LED 랜턴/헤드램프. 휴대폰은 절전. 라디오: KBS 1라디오 서울 FM 97.3 / AM 711. 응급 119."),
        ("물", "1인 1일 3.8L × 7일 (4인 106L ≈ 2L 생수 53병). 끓여 1분, 또는 무향 염소계 표백제 1L당 8방울."),
        ("식량", "1인 1일 2,000kcal × 7일. 즉석식품 위주. 부탄 버너 + 부탄 8개 이상, 환기."),
        ("전력", "파워뱅크 20,000mAh × 2 항상 만충. 라디오는 AM/FM 수동충전."),
        ("연락·서류·현금", "하루 3번 정해진 시각 체크인. 연락처 종이 2부. 소액권 현금 10~20만원. 신분증·보험·처방전 사본."),
    ]),
    ("en", "English", [
        ("Rule", "At home, for a week, with the radio."),
        ("Stage change (braking stone)", "Two news items plus one real-world sign in the same direction switch the stage. Act within eight hours of seeing the sign — by pre-set signals, not feelings."),
        ("Outage", "No elevators — use the stairs. Keep the fridge closed. LED lanterns and headlamps, never candles. Save phone power. Radio: NOAA Weather Radio 162.400–162.550 MHz (US) / BBC Radio 4 LW 198 kHz (UK). Emergency 911 (US) / 999 (UK)."),
        ("Water", "3.8 L per person per day × 7 days. Boil for one minute, or 8 drops of unscented bleach per litre."),
        ("Food", "2,000 kcal per person per day × 7 days, ready-to-eat first. Butane stove with 8+ cans, ventilate."),
        ("Power", "Two 20,000 mAh power banks kept full. A hand-crank AM/FM radio."),
        ("Contact · papers · cash", "Three check-ins a day at set times. Two paper contact lists. Small notes of cash. Copies of ID, insurance and prescriptions."),
    ]),
    ("zh", "中文", [
        ("原则", "在家里，一周，用收音机。"),
        ("阶段切换（制动石）", "两条新闻加一个现实征兆方向一致时切换阶段；看到征兆后 8 小时内执行。靠预定的信号判断，不靠情绪。"),
        ("停电", "不坐电梯，走楼梯。不要开冰箱。用 LED 灯，不用蜡烛。手机省电。收音机：中国之声（北京 FM 106.1 / AM 639）。急救 120 · 火警 119 · 报警 110。"),
        ("水", "每人每天 3.8 升 × 7 天。煮沸 1 分钟，或每升加 8 滴无香漂白水。"),
        ("粮食", "每人每天 2,000 千卡 × 7 天，以即食为主。卡式炉加 8 个以上气罐，注意通风。"),
        ("电力", "两个 20,000mAh 充电宝保持满电。手摇 AM/FM 收音机。"),
        ("联络·证件·现金", "每天 3 次定时报平安。纸质联络表 2 份。小额现金。身份证、保险、处方复印件。"),
    ]),
    ("ja", "日本語", [
        ("原則", "家で、一週間、ラジオで。"),
        ("段階の切り替え（ブレーキストーン）", "ニュース2件＋現実の兆候1件が同じ方向なら段階を切り替える。兆候を見てから8時間以内に実行。感情ではなく決めた信号で判断。"),
        ("停電", "エレベーターに乗らず階段。冷蔵庫は開けない。ろうそくではなく LED ランタン。スマホは省電力。ラジオ：NHKラジオ第1（東京 AM 594kHz）。119。"),
        ("水", "1人1日 3.8L × 7日。1分煮沸、または無香の塩素系漂白剤を1Lに8滴。"),
        ("食料", "1人1日 2,000kcal × 7日、即食中心。カセットコンロ＋ボンベ8本以上、換気。"),
        ("電力", "20,000mAh モバイルバッテリー2台を常に満充電。手回し AM/FM ラジオ。"),
        ("連絡・書類・現金", "1日3回決まった時刻に安否確認。連絡先の紙2部。小額紙幣の現金。身分証・保険・処方箋のコピー。"),
    ]),
]


def write_quick():
    blocks = []
    for lang, label, items in QUICK_SECTIONS:
        rows = "".join(f"<dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd>" for k, v in items)
        blocks.append(f'<section id="q-{lang}"><h2>{html.escape(label)}</h2><dl>{rows}</dl><p class="noprint"><a href="{"https://dogebi.github.io/family-ai-blackout-qa/" if lang=="ko" else f"https://dogebi.github.io/family-ai-blackout-qa/{lang}/"}">퀴즈 / Quiz →</a> · <a href="https://dogebi.github.io/family-ai-blackout-plan/">지침서 / Playbook →</a></p></section>')
    page = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>가족 행동명령서 — 핵심 요약 (4개 언어)</title>
<style>
:root{--paper:#f7f4ec;--paper2:#efeadd;--ink:#17160f;--ink2:#403d33;--ink3:#6c675a;--rule:#d9d2bf;--accent:#b23a12;--card:#fbf9f2}
body{margin:0;background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic","Hiragino Sans",sans-serif;font-size:15px;line-height:1.6}
.wrap{max-width:900px;margin:0 auto;padding:26px 20px 60px}
h1{font-family:Georgia,"Nanum Myeongjo",serif;font-size:26px;margin:0 0 4px}
section{border:1px solid var(--rule);background:var(--card);padding:14px 18px;margin:0 0 16px}
h2{font-family:Georgia,"Nanum Myeongjo",serif;font-size:19px;margin:0 0 8px}
dt{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11.5px;letter-spacing:.04em;color:var(--ink3);margin-top:8px}
dd{margin:2px 0 0}
a{color:var(--accent)}
</style>
</head>
<body><div class="wrap">
<h1>가족 행동명령서 — 핵심 요약</h1>
<p style="color:var(--ink3);font-size:13px;margin:0 0 14px">정전·단수·식량 위기에 대한 행동 원칙 요약 (한국어 · English · 中文 · 日本語)</p>
""" + "\n".join(blocks) + "\n</div></body>\n</html>\n"
    (OUT / "quick.html").write_text(page, encoding="utf-8")
    print("quick written")


def build():
    answer_key = {q["id"]: q["a"] for q in Q}
    (OUT / "server").mkdir(parents=True, exist_ok=True)
    (OUT / "server" / "answer_key.json").write_text(json.dumps(answer_key, ensure_ascii=False), encoding="utf-8")
    for lang in LANGS:
        ui = dict(UI[lang]); ui.update(UI2[lang])
        ui["hint"] = ui["hint"] + " · " + ui["gateNote"] + " · " + ui["firstRule"]
        data = {
            "lang": lang,
            "ui": {k: ui[k] for k in ("correct","wrong","why","sectionScore","progress","verdictGood","verdictMid","verdictLow",
                                      "hintRate","hintBeat","boardTitle","boardEmpty","rank","name","phone","scoreCol","when","langCol",
                                      "maskedNote","submitted","submitFail","submitPending","submittedFirst","gateErr","noteCount","who","change","wrongBtn","wrongAll","wrongNone","ratesTitle","ratesEmpty","consent","groupLabel","groupNote","groupSwitchAll","groupSwitchMine","shareCard","distTitle","distAvg","distLbl","growth","comboLine","comboMissing","comboLink","worksheetLabel","quickLabel","firstRule","firstGraded","scenarioLabel","tMaster","tNear","tWater","tRadio","tStory","tPlan","tGroup","badgesLabel","titlesLabel","dailyLabel","groupCompare","groupEmpty","pracBtn","pracTitle","pracEmpty","pracDone","pracProgress","pracClose","comboLabel","comboBest","hofTitle","sigLabel")},
            "sections": [{"title": s[lang]} for s in SECTIONS],
            "questions": [{"id": q["id"], "sec": q["sec"], "q": q["q"][lang],
                           "opts": [o[lang] for o in q["opts"]], "a": q["a"], "why": q["why"][lang]} for q in Q],
        }
        js_data = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
        links=[]
        root = (lang == "ko")
        for l in LANGS:
            if l == lang:
                href = "./"
            elif root:
                href = f"{l}/"
            elif l == "ko":
                href = "../"
            else:
                href = f"../{l}/"
            links.append(f'<a class="{"on" if l==lang else ""}" href="{href}" data-l="{l}">{LANG_LABEL[l]}</a>')
        langs_html="".join(links)
        summary="".join(f"<li>{html.escape(x)}</li>" for x in ui["summary"])
        t = TITLES[lang]
        admin_href = "admin/" if lang == "ko" else "../admin/"
        page = HTML_T.format(
            lang=lang, title=html.escape(t[0]), desc=html.escape(t[1]), css=CSS,
            kicker=html.escape(ui["kicker"]), kicker2=html.escape(ui["kicker"]),
            h1=ui["h1"], lede=html.escape(ui["lede"]),
            summaryTitle=html.escape(ui["summaryTitle"]), summary=summary,
            plan=PLAYBOOK[lang], linkPlaybook=html.escape(ui["linkPlaybook"]),
            langs=langs_html, print=html.escape(ui["print"]),
            progress=html.escape(ui["progress"]), reset=html.escape(ui["reset"]),
            wrongBtn=html.escape(ui["wrongBtn"]), ratesTitle=html.escape(ui["ratesTitle"]),
            consent=html.escape(ui["consent"]),
            groupLabel=html.escape(ui["groupLabel"]),
            shareCard=html.escape(ui["shareCard"]), distTitle=html.escape(ui["distTitle"]),
            pracBtn=html.escape(ui["pracBtn"]),
            worksheetLabel=html.escape(ui["worksheetLabel"]), quickLabel=html.escape(ui["quickLabel"]),
            wsHref="worksheet.html", quickHref=("quick.html" if lang=="ko" else "../quick.html"),
            scenarioLabel=html.escape(ui["scenarioLabel"]), badgesLabel=html.escape(ui["badgesLabel"]), dailyLabel=html.escape(ui["dailyLabel"]),
            hint=html.escape(ui["hint"]), verdictNote=html.escape(VERDICT_NOTE[lang]),
            footerLeft=html.escape(FOOT[lang][0]), footerRight=html.escape(FOOT[lang][1]),
            gateTitle=html.escape(ui["gateTitle"]), gateNote=html.escape(ui["gateNote"]),
            nameLabel=html.escape(ui["nameLabel"]), phoneLabel=html.escape(ui["phoneLabel"]),
            start=html.escape(ui["start"]), boardTitle=html.escape(ui["boardTitle"]),
            adminHref=admin_href, adminLink=html.escape(ui["adminLink"]),
            apiBase=API_BASE,
            manifestHref="./manifest.webmanifest" if lang=="ko" else "../manifest.webmanifest",
            iconHref="./icons/icon-192.png" if lang=="ko" else "../icons/icon-192.png",
            swHref="./sw.js" if lang=="ko" else "../sw.js",
            autolang=(AUTOLANG if lang=="ko" else ""),
            data=js_data, js=JS,
        )
        dest = OUT / ("index.html" if lang=="ko" else f"{lang}/index.html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
        print(lang, len(page), dest)
    # admin page (noindex)
    admin_html = ADMIN_T.replace("__API_BASE__", json.dumps(API_BASE)).replace("__TOTAL__", str(len(Q)))
    adest = OUT / "admin" / "index.html"
    adest.parent.mkdir(parents=True, exist_ok=True)
    adest.write_text(admin_html, encoding="utf-8")
    print("admin", len(admin_html), adest)
    print("answer_key:", len(answer_key), "questions ->", OUT / "server" / "answer_key.json")
    write_pwa()
    write_worksheets()
    write_quick()

if __name__ == "__main__":
    build()
