# 캠팟 홈페이지 생성 스크립트
# 사용법: python3 build.py  → 각 페이지 .html 파일이 만들어집니다.
# 내용 수정은 아래 PAGES 부분, 공통 머리말/꼬리말은 HEADER/FOOTER 부분을 고치면 됩니다.

IMG = "https://cdn.imweb.me/thumbnail/"
UP = "https://cdn.imweb.me/upload/S20260521c4d4729416b10/"
NAVER = "https://map.naver.com/p/entry/place/2081096086?placePath=%2Froom%3Ffrom%3Dmap%26fromPanelNum%3D1%26additionalHeight%3D76%26timestamp%3D202609071627%26locale%3Dko%26svcName%3Dmap_pcv5%26businessCategory%3Dcamping%26entry%3Dbmp&amp;c=15.00,0,0,0,dh"
INSTA = "https://www.instagram.com/campot_glamping/"

MENU = [
    ("Prologue", "prologue", []),
    ("Special", "pot-bbq", [("항아리 바베큐", "pot-bbq"), ("캠크닉", "camcnic"), ("불멍텐트", "bulmung-tent"), ("산책로", "walkingtrails"), ("체험농장", "farm-experience")]),
    ("Rooms", "map", [("시설배치도", "map"), ("큰방", "big"), ("작은방", "small"), ("단체", "group")]),
    ("Reservation", "guide", [("이용안내", "guide"), ("실시간 예약", NAVER), ("공지사항", "notice")]),
    ("Location", "Location", []),
]


def href(u):
    return u if u.startswith("http") else "/" + u


def ext(u):
    return ' target="_blank" rel="noopener"' if u.startswith("http") else ""


def header(home):
    items = ""
    for name, url, sub in MENU:
        subs = "".join(f'<li><a href="{href(u)}"{ext(u)}>{n}</a></li>' for n, u in sub)
        items += f'<li><a href="{href(url)}">{name}</a>{"<ul>" + subs + "</ul>" if sub else ""}</li>'
    return f'''<header class="hd{' home' if home else ''}" id="hd">
<div class="hin">
<a class="logo" href="/"><img class="lw" src="{UP}fcfd731ba8420.png" alt="캠팟 - 용인 항아리 바베큐, 글램핑"><img class="lg" src="{UP}5660e2b5f1735.png" alt="캠팟 - 용인 항아리 바베큐, 글램핑"></a>
<nav><ul class="gnb">{items}</ul></nav>
<a class="rbtn" href="{NAVER}" target="_blank" rel="noopener">실시간 예약하기</a>
<button class="mbtn" id="mbtn" aria-label="메뉴">☰</button>
</div>
</header>'''


def footer():
    menu = ""
    for name, url, sub in MENU:
        subs = "".join(f'<li><a href="{href(u)}"{ext(u)}>{n}</a></li>' for n, u in sub)
        menu += f'<li><a href="{href(url)}">{name}</a>{"<ul>" + subs + "</ul>" if sub else ""}</li>'
    return f'''<footer class="ft">
<div class="fin">
<div class="fcols">
<div class="finfo">
<h5>Location</h5><p>경기도 용인시 처인구 양지읍 교동로18번길86</p>
<h5>Bank</h5><p>기업 119-237920-04-017 농업회사법인 주식회사 탑그린</p>
<h5>Reservation</h5><p>Tel <a href="tel:01026231886">010-2623-1886</a></p>
</div>
<ul class="fmenu">{menu}</ul>
</div>
<div class="fbiz">
<p>상호명: 농업회사법인 주식회사 탑그린 &nbsp; 대표자: 전재웅</p>
<p>사업장주소: 경기 용인시 처인구 양지읍 교동로18번길86 (양지리) 캠팟 &nbsp; 연락처: 010-2623-1886</p>
<p>사업자등록번호: 8438701557</p>
<p>통신판매업신고번호: 제2026-용인처인-01773호 &nbsp; 대표자 이메일: campot1886@gmail.com</p>
<a class="insta" href="{INSTA}" target="_blank" rel="noopener" aria-label="인스타그램"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
<p class="copy">Copyright © 2026 캠팟 - 용인 항아리 바베큐, 글램핑 All rights reserved.</p>
</div>
</div>
</footer>'''


def page(file, title, body, home=False, desc="용인 글램핑 & 야외 항아리 바비큐, 숙박 부담 없이 즐기는 도심 속 힐링 캠프, 캠팟"):
    t = "캠팟 - 용인 항아리 바베큐, 글램핑" if not title else f"{title} : 캠팟 - 용인 항아리 바베큐, 글램핑"
    html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="캠팟 - 용인 항아리 바베큐, 글램핑">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{UP}3b0b996c53fea.png">
<link rel="icon" href="{IMG}20260901/354c6889aa9c3.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&family=Noto+Sans+KR:wght@300;400;500;700&display=swap">
<link rel="stylesheet" href="/style.css">
</head>
<body{' class="is-home"' if home else ''}>
{header(home)}
<main>
{body}
</main>
{footer()}
<script src="/site.js"></script>
</body>
</html>
'''
    with open(file + ".html", "w", encoding="utf-8") as f:
        f.write(html)


def banner(img, en, ko):
    return f'<section class="sbanner" style="background-image:url({img})"><div><h2>{en}</h2><p>{ko}</p></div></section>'


def tabs(group, cur):
    sub = dict((m[0], m[2]) for m in MENU)[group]
    return '<nav class="tabs">' + "".join(
        f'<a href="{href(u)}"{ext(u)}{" class=on" if u == cur else ""}>{n}</a>' for n, u in sub) + "</nav>"


def blocks(items):
    """items: [(제목, [줄, ...]), ...]"""
    out = ""
    for h, lines in items:
        out += f'<div class="blk fade"><h4>{h}</h4>' + "".join(f"<p>{l}</p>" for l in lines) + "</div>"
    return out


# ---------------- 홈 ----------------
home = f'''
<section class="hero" style="background-image:url({IMG}20260828/d195da27df29b.jpg)">
<div class="hcon">
<img class="hlogo" src="{UP}402c326195ba8.png" alt="">
<h1>용인 글램핑 &amp; 야외 항아리 바비큐</h1>
<p>숙박 부담 없이 즐기는 도심 속 힐링 캠프, 캠팟</p>
<a class="obtn" href="https://naver.me/xIF0Cam7" target="_blank" rel="noopener">예약하기</a>
</div>
</section>
<section class="tiles">
<a class="fade" href="/map" style="background-image:url({IMG}20260901/2f3938c3a6eac.png)"><span>글램핑</span></a>
<a class="fade" href="/pot-bbq" style="background-image:url({IMG}20260915/7d467e13013d7.png)"><span>캠크닉</span></a>
<a class="fade" href="/farm-experience" style="background-image:url({IMG}20260901/df6d916f06ac5.png)"><span>체험장</span></a>
<a class="fade" href="/bulmung-tent" style="background-image:url({IMG}20261208/ceb3b0d4bb3b1.jpg)"><span>불멍텐트</span></a>
</section>
<section class="acc">
<h3>Accommodation</h3>
<div class="accl">
<a class="fade" href="/big"><img src="{IMG}20260825/72c6cb458df94.jpg" alt="큰방"><span>큰방 - 10.5</span></a>
<a class="fade" href="/small"><img src="{IMG}20260825/ac838271f0677.png" alt="작은방"><span>작은방 - 6.8</span></a>
<a class="fade" href="/group"><img src="{IMG}20260825/bb64ec93e4498.png" alt="단체"><span>단체</span></a>
</div>
</section>
<div class="pop" id="pop" hidden>
<div class="popin">
<a href="/notice"><img src="{UP}a49af2e69882c.png" alt="캠팟 매점 자유 이용권 이벤트"></a>
<div class="popb"><button id="popday">1일 동안 보지 않음</button><button id="popx">닫기</button></div>
</div>
</div>
'''
page("index", "", home, home=True)

# ---------------- Prologue ----------------
pro = banner(IMG + "20260825/1accf9a415c4f.png", "Prologue", "캠팟") + f'''
<section class="wrap pro">
<div class="pro1 fade"><img src="{IMG}20260821/9ba12198a035d.png" alt="">
<p class="big">자연이 머무는 안락한 쉼터,<br>캠팟(Campot)에 오신 것을 환영합니다.</p>
<p>용인 양지의 푸른 숲과 맑은 공기를 오롯이 품은 곳. 바쁜 일상에서 한 걸음 물러나 지친 몸과 마음을 달래줄 온전한 편안함을 찾고 계시나요?</p></div>
</section>
<section class="pro2" style="background-image:url({IMG}20260825/85952e0586e40.png)">
<p class="fade">캠팟은 자연 속의 낭만과 아늑한 휴식이 완벽한 조화를 이루는 감성 글램핑 공간입니다. '캠핑(Camping)'과 '항아리(Pot)'의 줄임말인 캠팟은, 육즙 가득한 항아리 바베큐를 컨셉으로 한 특별한 야외 캠핑 식당이자 휴식처입니다. 찾아주시는 모든 분이 잊지 못할 하루를 보내실 수 있도록 아래와 같은 다채로운 즐거움을 세심하게 준비했습니다.</p>
</section>
<section class="wrap feats">
<div class="fade"><img src="{IMG}20260824/5ec3810eb7b8a.jpg" alt=""><h4>시그니처 바베큐 &amp; 셀프 바베큐</h4><p>캠팟만의 전문적인 '항아리 바베큐' 식사는 물론, 매점에서 질 좋은 고기를 직접 구매하여 즐기는 '셀프 바베큐'까지 취향에 맞게 선택하여 이용하실 수 있습니다.</p></div>
<div class="fade"><img src="{IMG}20260824/f1eb2de2c9e24.jpg" alt=""><h4>어린이 &amp; 단체 체험 농원</h4><p>관광농원 사업을 함께 운영하고 있습니다. 캠팟 최상층에 위치한 체험농원에서는 어린이 체험 및 단체 체험이 가능해 아이들과 함께 오기 좋습니다.</p></div>
<div class="fade"><img src="{IMG}20260824/f4329f10632e7.jpg" alt=""><h4>워크샵 &amp; 단체 모임 완비</h4><p>족구장 등 다수가 함께 즐길 수 있는 편의 시설이 완비되어 있어, 대학교 MT나 회사 워크샵 등 단체 행사 예약에도 안성맞춤입니다.(족구장 완비)</p></div>
<div class="fade"><img src="{IMG}20260821/49baa6a23a7fb.jpg" alt=""><h4>반려견 동반 힐링 공간</h4><p>자연 속에서 누리는 최상의 안락함! 소중한 반려견과 함께 따뜻하고 아름다운 추억을 남길 수 있는 애견동반 가능합니다.(텐트내 동반x)</p></div>
</section>
<section class="wrap pro3 fade"><p>발길이 닿는 모든 곳에 머무시는 분들을 향한 정성을 담았습니다.<br>소중한 사람들과 함께 캠팟에서 특별하고 아름다운 추억을 만들어가시길 바랍니다.</p></section>
'''
page("prologue", "Prologue", pro)

# ---------------- Special ----------------
SP_BG = IMG + "20260824/6977473b8da31.jpg"
SP_BG2 = IMG + "20260821/0e26793cc848b.jpg"
BBQ_INFO = [
    ("이용안내", ["- 1부 12시~16시 (4시간 40,000원)", "- 2부 17시~22시 (5시간 50,000원)", "2부 숙박추가시 요금할인 최대~50%할인 (현장문의)", "당일바베큐이용 고객은 외부음식 반입이 불가합니다"]),
]
COOK = [
    ("조리방법", ["1. 숯을 넣고 일정한 간격으로 고기를 걸어준 후, 뚜껑을 덮어주세요.", "- 야채,소세지 20분/ 고기 50~60분",
              "2. 고기를 꺼낸 후 상온에서 5분간 레스팅 후 드시거나 취향에 따라 불판에 더 익혀 드세요.",
              "- 레스팅이란? 고기를 구운 직후 바로 자르지 않고 상온에서 몇 분 동안 안정시켜 끓어오른 육즙을 고기 전체로 퍼지게 하여 고기를 부드럽고 촉촉하게 만들어 주는 작업",
              "3. 따뜻하게 드시길 원하는경우 고기를 한덩어리씩 빼서 드시길 권장합니다.", "- 불판에 추가로 데워드실 경우 육즙이 빠질수 있습니다."]),
    ("주의사항", ["- 뚜껑을 열 때 뜨거운 열기가 나오니 얼굴을 가까이 대지 마세요.", "항아리가 뜨거우니 장갑은 2겹, 집게를 사용 해주세요."]),
]

bbq = banner(SP_BG, "Special", "시설안내") + tabs("Special", "pot-bbq") + f'''
<section class="wrap duo">
<div class="fade"><img src="{IMG}20260826/d8c191a6ab6cd.jpg" alt="항아리 바베큐"><h4>시그니처 바베큐 &amp; 셀프 바베큐</h4><p>캠팟만의 전문적인 '항아리 바베큐' 식사는 물론, 매점에서 질 좋은 고기를 직접 구매하여 즐기는 '셀프 바베큐'까지 취향에 맞게 선택하여 이용하실 수 있습니다.</p><p>(도착시 바로 항아리바베큐 식사를 원하실 경우 1시간전 전화문의)</p></div>
<div class="fade"><img src="{IMG}20260826/6ba36b45d61fa.jpg" alt="셀프 항아리 바베큐"><h4>&nbsp;</h4><p>항아리 대여후 Self로 항아리바베큐를 즐기실 수 있습니다</p></div>
</section>
<section class="wrap info">''' + blocks(BBQ_INFO + [("바베큐", ["- 셀프바베큐 이용시 숯 20,000원", "- 항아리바베큐 이용시 숯+항아리 35,000원", "바베큐 이용시 음식은 매점에서 구매가능 (외부음식 반입금지)"])] + COOK) + "</section>"
page("pot-bbq", "항아리 바베큐", bbq)
page("special", "Special", bbq)

camc = banner(SP_BG, "Special", "시설안내") + tabs("Special", "camcnic") + '<section class="wrap info">' + blocks(
    BBQ_INFO + [("바베큐", ["- 셀프바베큐 이용시 숯 20,000원", "- 항아리바베큐 이용시 숯+항아리 35,000원", "- 바베큐 이용시 음식은 매점에서 구매가능 (외부음식 반입금지)", "- 항아리바베큐 이용은 Self 조리이용입니다."]),
                ("애견이용안내", ["- 전화문의"])] + COOK) + "</section>"
page("camcnic", "캠크닉", camc)

tent = banner(SP_BG2, "Special", "시설안내") + tabs("Special", "bulmung-tent") + f'''
<section class="wrap one fade"><img src="{IMG}20261208/ab74a2f248dd8.png" alt="불멍텐트"></section>
<section class="wrap info">''' + blocks([("이용안내", ["- 예약문의 : 010-2623-1886", "- 불멍텐트1, 불멍텐트2, 불멍텐트3", "- 1부 12:00~16:00 (4시간 공간대여) 25,000원", "- 2부 17:00~21:00 (4시간 공간대여) 30,000원", "- 불멍존 항아리바베큐 가능"])]) + "</section>"
page("bulmung-tent", "불멍텐트", tent)

trail_imgs = ["17703cc6ed3c1", "a80f6a3fb35ce", "7dc61c21c7ef0", "10dddccc8f24a", "b60ef520005f1", "d2b3a3ed5ac9f", "5a61926610f99",
              "8541b838e4ae4", "687761657849b", "c14b12ede3d2f", "eb6e65cbb45c3", "1998688b1b809", "20f51faca70f1", "61dce33629f6e"]
trail = banner(SP_BG2, "Special", "시설안내") + tabs("Special", "walkingtrails") + '<section class="wrap gal">' + "".join(
    f'<img class="fade" src="{IMG}20260908/{i}.jpg" alt="산책로" loading="lazy">' for i in trail_imgs) + '</section><section class="wrap info">' + blocks(
    [("이용안내", ["- 도보 3분거리 등산로", "- 금륜사 가는길"])]) + "</section>"
page("walkingtrails", "산책로", trail)

farm = banner(SP_BG2, "Special", "시설안내") + tabs("Special", "farm-experience") + f'''
<section class="wrap one fade"><img src="{IMG}20260831/eabf4844eff4b.jpg" alt="체험농장"><p class="ready">준비중입니다</p></section>'''
page("farm-experience", "체험농장", farm)

# ---------------- Rooms ----------------
mp = tabs("Rooms", "map") + f'''
<section class="wrap one fade"><img src="{IMG}20260902/3c77b1daa8d3e.png" alt="시설배치도">
<p>반려견은 텐트안으로 출입이 불가능합니다</p><p>수건은 매점에서 드립니다</p><p>추가비용 : 1인 15,000원 (4인가족 예약시 어린이 2명은 추가비X, 침구류 별도 20,000원)</p></section>
<section class="wrap info">''' + blocks([("캠핑장 안전수칙", [
    "예약된 장소에서 소화기 위치, 대피로를 확인", "글램핑장내 20km이하 서행운행 및 지정된 장소에 주차", "예약인원외 방문객 입장불가(추가시 추가금 발생)",
    "이용시간 : 이용시작일 오후 3시부터 종료일(다음날) 오전11시까지", "매너타임 : PM 10:00 ~ AM 07:00", "차량의 이동금지, 과도한 조명, 고성방가 및 불꽃놀이 금지",
    "캠핑장주변 해충이나 맹독류, 산짐승이 있을 수 있으니 항상 주의", "동반 어린이의 안전에 주의, 안전 부주의로 인한 사고는 책임지지 않습니다.", "계단 미끄러움 유의",
    "텐트내 난방기 사용시에는 상,하부개방 및 비치된 일산화탄소 경보기 사용", "발생된 쓰레기는 분리수거하시어, 퇴거시 지정된 장소에 배출 (각 텐트 입구쪽 데크에 분리수거함에 분리수거)",
    "전력소모가 많은 전열기구(700W이상) 사용자제", "취사 및 난방기구 이용시 사고, 화재발생 유의", "텐트내에서 화기 사용 금지, 부탄가스 사용금지",
    "캠핑장 내 시설물 사용에 있어 고의나 과실로 시설물 파손 및 분실시 변상 또한 도난, 분실사고가 발생하지 않도록 주의, 직접관리",
    "화재발생시 캠핑장 내 소화기로 초기진압후 관리자 및 119에 신고", "이용수칙을 지키지 않을 시 퇴실조치", "재난, 재해 사고발생 우려시 관리자의 퇴실 요구에 따라야함",
    "항아리바베큐 조리시 - 항아리 뜨거움주의, S고리 뜨거움주의(남녀노소주의)", "뜨거운음식 (컵라면 등)유의"])]) + "</section>"
page("map", "시설배치도", mp)
page("rooms", "Rooms", mp)

ROOMS = {
    "big": ("큰방", "34.7m²(10.5평)", "2, 3, 4, 7, 8", "2인 (최대5인)", (180000, 250000, 300000),
            ["9e3b5a07dd3ea.png", "fe0330c953c11.png", "e019713046ca2.png", "31c8cfec5cd7e.jpg", "8dc1ed46f6231.png"],
            ["b30c0fed11159.png", "72dae374fae01.png", "1be57c88e6e91.png", "62a0de39f6ab0.jpg", "01289686c815b.png"]),
    "small": ("작은방", "22.4m²(6.8평)", "1, 9", "2인 (최대4인)", (150000, 200000, 250000),
              ["0f8288d13bcba.png", "788197b5ef2f9.png", "803dd3b315c45.png", "7d9942c89b456.png", "ed46d70da96d6.png"],
              ["1e7c400f66ae6.png", "68bcce2686265.png", "f203af7b773f8.png", "50a73a7a9712b.png", "aeb6fb46ed845.png"]),
    "group": ("단체", "22.4m²(6.8평) 2개연결", "5, 6", "4인 (최대10인)", (300000, 400000, 500000),
              ["99e6501be23f4.png", "45ba486b92af5.png", "d487419425211.png", "0636e59e90114.png", "4e58a1647ce27.png", "0526e7b06dd07.png"],
              ["010bef74ab1e4.png", "b3cf3113905c3.png", "be588909e5a8a.png", "ba107844f3b48.png", "83e6f90b4934d.png", "82c64f5512b85.png"]),
}
for slug, (nm, size, no, cap, pr, top, gal) in ROOMS.items():
    slides = "".join(f'<div style="background-image:url({IMG}20260825/{i})"></div>' for i in top)
    imgs = "".join(f'<img src="{IMG}20260825/{i}" alt="{nm}" loading="lazy">' for i in gal)
    w = lambda v: f"{v:,}"
    body = f'<section class="slider" id="slider">{slides}</section>' + tabs("Rooms", slug) + f'''
<section class="wrap room">
<div class="rgal">{imgs}</div>
<aside class="rinfo">
<div class="blk"><h4>{nm}</h4><p>- {size}</p><p>- {no}</p></div>
<div class="blk"><h4>객실안내</h4><p>- 체크인 : 오후 3시</p><p>- 체크아웃 : 오전 11시</p><p>- 인원 : {cap}</p><p>- 텐트내에 애견동반 불가 (목줄,기저귀 착용 필수)</p></div>
<div class="blk"><h4>금액 <small>(단위:원)</small></h4>
<table><tr><th>구분</th><th>비수기</th><th>준성수기</th><th>성수기</th></tr><tr><td>{nm}</td><td>{w(pr[0])}</td><td>{w(pr[1])}</td><td>{w(pr[2])}</td></tr></table>
<p>- 추가비용 : 1인 15,000원 (4인가족 예약시 어린이 2명은 추가비X) ex) 성인 3명 1인당 추가비용 15,000원 (침구류 별도 20,000원)</p></div>
<div class="blk"><h4>바베큐</h4><p>- 셀프바베큐 이용시 숯 20,000원</p><p>- 항아리바베큐 캠팟매점 이용시 숯+항아리 35,000원</p><p>- 외부음식 반입시 숯+항아리+S고리 대여 50,000원</p></div>
<div class="blk"><h4>비품 및 시설</h4><p>- 욕실용품, 드라이기, 수건, 전자렌지, 냉장고, TV, 침대, 식탁. 취사도구, 난방, 에어컨</p></div>
<a class="gbtn" href="{NAVER}" target="_blank" rel="noopener">예약하기</a>
</aside>
</section>'''
    page(slug, nm, body)

# ---------------- Reservation ----------------
RES_BG = IMG + "20260825/9f53cb6b7ae51.png"
refund = [("10일 전 취소시", "공제금액 없음")] + [(f"{d}일 전 취소시", f"{(10 - d) * 10}% 공제") for d in range(9, 0, -1)] + [("이용일 당일", "100% 공제(환불 불가)")]
guide = banner(RES_BG, "Reservation", "예약안내") + tabs("Reservation", "guide") + '<section class="wrap info">' + blocks([
    ("예약안내", ["- 예약방법 : 네이버예약 + 전화 (상담시간 : 오전 9시~오후 6시)", "- 예약문의 : 010-2623-1886", "- 예약계좌 : 기업 119-237920-04-017 농업회사법인 주식회사 탑그린"]),
    ("바베큐", ["- 셀프바베큐 이용시 숯비용 20,000원", "- 항아리 이용금액 결제후 매점에서 고기, 야채, 고구마, 버섯, 대파 등 취향에 맞게 구매후 이용부탁드립니다"]),
    ("애견이용안내", ["- 추가요금 : 소형견 마리당 20,000원, 대형견 출입불가(10kg)", "- 애견동반 울타리안쪽에서 오프리쉬 가능. 오프리쉬가 가능한만큼 매너벨트는 필수입니다.",
                "- 반려견은 텐트안에 절대 출입불가", "- 짖음이 너무 심하여 타 이용객에게 피해를 주거나 기물을 파손할 경우, 퇴실 조치 및 기물 파손에 대한 배상이 청구될 수 있습니다."]),
    ("유의사항", ["미성년자는 보호자 동반 없이 이용 하실 수 없습니다.", "객실내에서는 절대 금연입니다."]),
    ("입금 및 예약확인", ["- 입금 시 예약자와 입금자명이 다를 경우 필히 확인 전화 주십시오.", "- 실시간예약 달력으로 예약시 발송되는 문자(객실,투숙일,요금)를 확인하세요."]),
    ("최대인원 초과시", ["- 최대인원 초과시 입실 및 환불이 불가합니다.", "- 1실 이상 예약은 사전 협의 후 예약하시기 바랍니다."]),
    ("입실시간", ["- 이용당일 15:00 ~ 22:00 까지입니다.", "- 22시 이후 펜션에 도착하실 경우 미리 연락하셔야 하며, 사전 연락이 없을 경우 입실을 제한 받을 수 있습니다."]),
    ("퇴실시간", ["- 마지막 이용일 오전11시까지입니다.", "- 다음 이용인을 위하여 퇴실시간을 준수해 주시기 바랍니다."]),
    ("객실정리", ["- 객실정리 후 퇴실점검을 받으셔야 합니다. 점검 후 객실키를 반납해 주세요.", "- 이용중 집기 파손 시에는 펜션지기에게 알려주시기 바랍니다", "- 쓰레기는 지정된 장소에 분리하여 주시기 바랍니다."]),
    ("취사 및 바베큐", ["- 오후 11시 이후의 바베큐장 이용 및 고성방가는 타 객실손님을 위하여 금하오니 양해 바랍니다.",
                  "- 객실내에서는 육류(삼겹살/튀김류) 구이를 금하오니 실외 지정된 장소 및 바베큐 시설을 이용하시길 부탁드립니다. (화재 및 냄새로 인한 타손님 배려 차원입니다)"]),
    ("환불규정", ["올바른 예약문화 정착을 위하여 캠팟에서는 예약 취소시 환불기준을 아래와 같이 운영하고 있사오니 꼭 확인을 하시고 예약해 주시기 바랍니다.",
              "- 환불액은 객실전체요금에서 환불됩니다.", "- 환불은 입금자명으로 되며 입금시 송금수수료는 제외한 후 입금됩니다."]),
]) + '<div class="blk fade"><table class="rt"><tr><th>이용일 기준</th><th>취소 수수료</th></tr>' + "".join(
    f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in refund) + "</table></div></section>"
page("guide", "이용안내", guide)
page("Reservation", "Reservation", guide)

notice = banner(IMG + "20260828/4ed84eb6b5448.png", "Reservation", "예약안내") + tabs("Reservation", "notice") + f'''
<section class="wrap board">
<h3>공지사항</h3>
<table><tr><th>No</th><th>제목</th><th>글쓴이</th><th>작성시간</th></tr>
<tr><td>1</td><td><a href="/notice-review-event">캠팟 영수증 리뷰 이벤트 | 매점 자유 이용권 증정</a></td><td>관리자</td><td>2026-09-12</td></tr></table>
</section>'''
page("notice", "공지사항", notice)

post = banner(IMG + "20260828/4ed84eb6b5448.png", "Reservation", "예약안내") + tabs("Reservation", "notice") + f'''
<section class="wrap post">
<h3>캠팟 영수증 리뷰 이벤트 | 매점 자유 이용권 증정</h3>
<p class="meta">공지사항 · 2026-09-12</p>
<img src="{UP}63a5e721497d2.png" alt="">
<p>캠팟을 이용해주신 분들을 위해 간단한 리뷰 이벤트를 준비했습니다.</p>
<p>네이버 영수증 리뷰를 작성해주시면 5,000원 매점 자유 이용권을 드리고 있습니다.</p>
<p>영수증 리뷰와 함께 네이버 클립까지 작성해주시면 10,000원 매점 자유 이용권을 제공해드려요.</p>
<p>매점 자유 이용권은 고기, 마시멜로, 오로라, 음료, 과자 등 캠팟 매점에서 판매 중인 다양한 상품에 자유롭게 사용하실 수 있습니다.</p>
<p>이용 후 남겨주시는 솔직한 후기는 캠팟을 운영하는 데 큰 도움이 됩니다.</p>
<p>캠핑을 조금 더 즐겁게 즐기실 수 있도록 준비한 작은 혜택이니 많이 이용해주세요.</p>
<h4>이벤트 혜택</h4>
<p>네이버 영수증 리뷰 작성 → 5,000원 매점 자유 이용권</p>
<p>네이버 영수증 리뷰 + 클립 작성 → 10,000원 매점 자유 이용권</p>
<a class="gbtn" href="/notice">목록</a>
</section>'''
page("notice-review-event", "캠팟 영수증 리뷰 이벤트", post)

# ---------------- Location ----------------
loc = banner(IMG + "20260825/c3fb359f797d9.jpg", "Location", "오시는길") + '''
<section class="map"><iframe title="캠팟 지도" loading="lazy" src="https://maps.google.com/maps?q=%EA%B2%BD%EA%B8%B0%EB%8F%84%20%EC%9A%A9%EC%9D%B8%EC%8B%9C%20%EC%B2%98%EC%9D%B8%EA%B5%AC%20%EC%96%91%EC%A7%80%EC%9D%8D%20%EA%B5%90%EB%8F%99%EB%A1%9C18%EB%B2%88%EA%B8%B8%2086&z=15&output=embed"></iframe></section>
<section class="wrap addr fade">
<p><b>― Address</b> 경기도 용인시 처인구 양지읍 교동로18번길86</p>
<p><b>― Tel</b> <a href="tel:01026231886">010-2623-1886</a></p>
<a class="gbtn" href="https://naver.me/xIF0Cam7" target="_blank" rel="noopener">네이버 지도로 보기</a>
</section>'''
page("Location", "Location", loc)

print("done")
