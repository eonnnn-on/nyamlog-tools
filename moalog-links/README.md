# 모아로그 링크 페이지 (`/moalog-links/`)

스레드 **[@moalog_kr](https://www.threads.com/@moalog_kr)** 프로필에 걸어두는 모아로그 링크 모음 페이지.
네이버 블로그 바로가기 + 최근 소개한 제휴 상품 카드가 세로로 쌓이는 모바일 1페이지입니다.

- 주소: <https://eonnnn-on.github.io/nyamlog-tools/moalog-links/>
- 공개 페이지입니다. **개인 자산·투자·일정 등 사적 정보는 넣지 않습니다** (블로그·제휴 큐레이션 전용).

## 카드 추가·수정

1. `links.json` 의 `items` 배열 맨 앞에 항목을 추가합니다.

   ```json
   {
     "title": "상품명",
     "price": "9,900원",
     "source": "토스쇼핑",
     "url": "https://toss.shopping/_m/XXXXXX",
     "image": "img/상품명.jpg",
     "added": "2026-12-09"
   }
   ```

2. 썸네일을 `img/` 에 240×240 정사각형 JPG로 저장합니다 (상품 페이지의 `og:image` 를 받아 가운데 크롭).
3. `updated` 를 오늘 날짜로 바꿉니다.
4. `python3 build.py` → `index.html` 재생성 → 커밋·푸시 (GitHub Pages가 1~2분 내 반영).

카드가 20개를 넘으면 오래된 항목부터 지웁니다(첫 화면 스크롤 길이 유지).

## 구성

```
moalog-links/index.html     빌드 결과물 (직접 고치지 말고 build.py 로 생성)
moalog-links/links.json     카드 데이터 (여기만 고치면 됨)
moalog-links/template.html  HTML/CSS 템플릿
moalog-links/build.py       links.json + template.html → index.html
moalog-links/img/           썸네일·프로필 이미지
```

의존성 없음(Python 3 표준 라이브러리). 외부 스크립트·폰트·추적 도구를 쓰지 않습니다.

## 고지

카드 링크는 모두 제휴 링크이며, 페이지 하단에 공정위 대가성 고지 문구를 고정으로 넣습니다
(`links.json` 의 `disclosure`). 링크에는 `rel="sponsored nofollow"` 가 붙습니다.
