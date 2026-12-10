"""Product facts for the portfolio (owner 2026-12-10): no discounts; specs taken from real products on sale
(the fictional brands borrow the numbers of a comparable real product; see docs/FACTS.md for the sources)."""

LIQUOR = {
    # ref: Graham Norton Pink Gin (rose & cranberry, 40%, 700ml); price ≈ Gordon's Premium Pink 700ml AUD 55.99
    'gin': dict(abv='40%', vol='700ml', price='49,000원',
                ingr='주정(곡물), 주니퍼베리, 크랜베리, 히비스커스, 핑크페퍼, 레몬 필', serve='진 45ml + 토닉워터 120ml, 크랜베리 몇 알'),
    # ref: GS25 고도주 캔하이볼 (9.5%, 500ml, 4,000원)
    'fizz': dict(abv='9.5%', vol='500ml', price='4,000원',
                 ingr='정제수, 위스키(스카치), 블랙체리 농축액, 정제당, 탄산가스, 구연산', serve='차갑게, 얼음 가득 채운 잔에'),
    # ref: 21 Seeds Grapefruit Hibiscus Blanco Tequila (35%, 750ml, US$26.99)
    'feliz': dict(abv='35%', vol='750ml', price='37,000원',
                  ingr='블루 아가베 데킬라 블랑코, 히비스커스 꽃, 천연 향료', serve='샷 30ml에 라임 한 조각, 굵은 소금'),
    # ref: 복순도가 손막걸리 (6.5%, 935ml, 12,000원)
    'snow': dict(abv='6.5%', vol='935ml', price='12,000원',
                 ingr='쌀(국내산), 정제수, 누룩, 효모 · 무방부제, 병 속 자연 발효 탄산', serve='차게 해서, 흔들지 말고 천천히 따르기'),
    # ref: 세인트 로렌츠 글루바인 19,000원 · Aldi Specially Selected Glühwein 9.5% · Nürnberger Glühwein 1L
    'glow': dict(abv='9.5%', vol='1L', price='19,000원',
                 ingr='레드와인, 오렌지 필, 시나몬, 정향, 설탕', serve='냄비에 데워 김이 오를 때까지, 끓이지 않기'),
    # ref: Ardbeg 10 Years Old (46%, 700ml, 90,000–104,600원)
    'stac': dict(abv='46%', vol='700ml', price='105,000원', age='10년',
                 ingr='맥아(피트 처리), 정제수, 효모 · 버번 캐스크 숙성', serve='니트 또는 물 몇 방울'),
}

MUON = {
    # ref: 200g soy candles (Zara Home 200g US$29.90 · Soohyang 200g ≈ 45h)
    'still': dict(price='39,000원', spec='소이 왁스 200g · 연소 약 45시간 · 코튼 심지'),
    # ref: ProCook Boston stoneware 27cm (dishwasher · microwave safe) · Zara Home stoneware 4,900–20,900원
    'supper': dict(items=[('디너 플레이트', '지름 27cm', '20,900원'), ('디저트 플레이트', '지름 20cm', '15,900원'),
                          ('딥 볼', '지름 15cm', '12,900원'), ('머그', '용량 350ml', '12,900원')],
                   set_price='4P 세트 62,600원', care='식기세척기 사용 가능 · 전자레인지 사용 가능 · 오븐 불가'),
    # ref: linen-shade ceramic table lamps (22.5"/57cm tall, E26 base)
    'glowlamp': dict(price='129,000원', spec='리넨 갓 · 도자 받침 · 높이 57cm · E26 전구'),
}

RANOK = {
    'checkin': '16:00', 'checkout': '11:00',
    # Horizon ref: 빌라페이브 제주 A동 (기준 2명·최대 3명, 297,000원) · Salt ref: 알레그라 제주 3베드 218㎡ (775,000원)
    'rooms': [
        dict(name='Horizon Room', cap='기준 2인 · 최대 3인', size='1베드 독채', feat='오션뷰 자쿠지 · 통창 욕조', price='1박 297,000원부터'),
        dict(name='Tide Suite', cap='기준 2인 · 최대 4인', size='2베드 독채', feat='사계절 온수 프라이빗 풀 · 자쿠지', price='1박 480,000원부터'),
        dict(name='Salt House', cap='기준 4인 · 최대 8인', size='3베드 · 218㎡ 단독 2층', feat='온수 풀 · 야외 자쿠지 · 바비큐 데크', price='1박 775,000원부터'),
    ],
    'pool': '사계절 온수 풀 · 자쿠지 무료',
    'breakfast': '조식 바구니 (사전 신청, 유료)',
    'pet': '반려동물 동반 불가',
    'parking': '독채별 전용 주차',
    'address': '제주특별자치도 서귀포시 남원읍 (가상 주소)',
    'tel': '064-555-0108',
}
