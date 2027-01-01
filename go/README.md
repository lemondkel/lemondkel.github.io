# 앱 설치 링크 (기기별 스토어 자동 이동)

앱스토어 지원 주소로도 쓰는 페이지는 `support`(문의 메일)와 `privacy`(방침 주소)를 넣어요. 그러면 문의 안내가 보이고, 스토어로 자동 이동하지 않아요.

| 앱 | 링크 |
|---|---|
| História do Brasil (포르투갈어 페이지) | https://lemondkel.github.io/go/world-memory-brasil/ |
| Sejarah Indonesia (인도네시아어 페이지) | https://lemondkel.github.io/go/world-memory-indonesia/ |
| Lịch Sử Việt Nam (베트남어 페이지) | https://lemondkel.github.io/go/world-memory-vietnam/ |
| Dice Royale | https://lemondkel.github.io/go/dice-royale/ |
| Yellow Tape City: 재즈힙합 비트 | https://lemondkel.github.io/go/yellow-tape-city/ |
| 알약으로 살아남기 | https://lemondkel.github.io/go/alyak-survive/ |
| 약초노트 - 약용식물 도감 | https://lemondkel.github.io/go/herbnote/ |
| 수원알뜰지도 | https://lemondkel.github.io/go/suwon-altteul-map/ |
| 노미 - 내 폰을 먹고 크는 펫 | https://lemondkel.github.io/go/nomi/ |
| 재개발각 | https://lemondkel.github.io/go/jaegaebalgak/ |
| 통학카드 - 아이 하루 아파트 비교 | https://lemondkel.github.io/go/tonghakcard/ |
| 프라이어 - 선행연구 찾기 | https://lemondkel.github.io/go/prior/ |
| Monster World - 몬스터 클랜 | https://lemondkel.github.io/go/monster-world/ |
| 이다도시 | https://lemondkel.github.io/go/idadosi/ |
| 가리고 - 서류 사진 가림 | https://lemondkel.github.io/go/garigo/ |
| 프롬프트 편의점: AI 프롬프트 추천 | https://lemondkel.github.io/go/prompt-mart/ |
| 타란모아 - 타란튤라 샵 가격 모아보기 | https://lemondkel.github.io/taranmoa/ |

## 준비 중인 앱

`tools/apps.json` 에서 `play` 를 `true` 로, `appstore` 를 App Store 숫자 ID 로 바꾸고 `python3 tools/build_links.py` 를 돌리면 스토어 버튼과 자동 이동이 켜져요.

| 앱 | 링크 |
|---|---|
| 까망 - 검정고양이의 모든 것 | https://lemondkel.github.io/go/blackcat/ |
| 빌드업 SE: 소프트웨어공학 학습 | https://lemondkel.github.io/go/buildup-se/ |
| AI 뭐쓰지: 할 일별 AI 추천 | https://lemondkel.github.io/go/ai-pick/ |
| 한칸수학 - 초중고 수학 문제 풀이 | https://lemondkel.github.io/go/hankan/ |
| 오늘도 맑음 - 와이프 기분 좋게 하기 | https://lemondkel.github.io/go/wifesunny/ |
| 낫는법 - 질병별 회복·예방 백과사전 | https://lemondkel.github.io/go/natneunbeop/ |
| 냥수첩 | https://lemondkel.github.io/go/nyangsucheop/ |
| 맞수 - 기업 대 기업 비교 | https://lemondkel.github.io/go/matsu/ |
| 타란암수 | https://lemondkel.github.io/go/taranamsu/ |
| 타란수첩 | https://lemondkel.github.io/go/taransucheop/ |
| 득근딜 | https://lemondkel.github.io/go/gaindeal/ |
| 그냥 압축 - 광고 없는 압축 앱 | https://lemondkel.github.io/go/just-zip/ |
| 그냥 PDF - PDF 읽기, 합치기, 변환 | https://lemondkel.github.io/go/just-pdf/ |
| 모여라 한판 | https://lemondkel.github.io/go/hanpan/ |
| 남는콜 | https://lemondkel.github.io/go/namneuncall/ |
| 미미월드 | https://lemondkel.github.io/go/jwejwe/ |
| 말과 표결 | https://lemondkel.github.io/go/malgwapyogyeol/ |
| 멍냥모아 | https://lemondkel.github.io/go/petmoa/ |
| 미미의 달빛 낚시 | https://lemondkel.github.io/go/mimi/ |
| 밍쭁의 지뢰찾기 (Android만) | https://lemondkel.github.io/go/spidermine/ |
| 품앗이 (Android만) | https://lemondkel.github.io/go/pumasi/ |
| 토끼모아 | https://lemondkel.github.io/go/tokkimoa/ |
| 누가 낳았닭 | https://lemondkel.github.io/go/nuganatdak/ |
| 꾸리 - 여행 계획, 일정 짜기, 동선 (Android만) | https://lemondkel.github.io/go/kkuri/ |

# 딥링크 (앱이 깔려 있으면 앱이 바로 열리게)

`.well-known/assetlinks.json`(Android)과 `.well-known/apple-app-site-association`(iOS)은 `tools/apps.json` 에서 만들어요. 직접 고치지 말고 `python3 tools/build_links.py` 를 돌려 주세요.
웹 쪽만으로는 앱이 열리지 않아요. 앱에도 아래 설정이 들어간 버전이 나가야 해요. `SLUG` 는 앱마다 다른 이름이에요.

- Android `AndroidManifest.xml` 의 첫 화면 액티비티:
  ```xml
  <intent-filter android:autoVerify="true">
    <action android:name="android.intent.action.VIEW" />
    <category android:name="android.intent.category.DEFAULT" />
    <category android:name="android.intent.category.BROWSABLE" />
    <data android:scheme="https" android:host="lemondkel.github.io" android:pathPrefix="/go/SLUG/" />
  </intent-filter>
  ```
- iOS: App ID 의 Associated Domains 기능을 켜고 entitlements 에 `com.apple.developer.associated-domains` = `applinks:lemondkel.github.io`.
- 특정 화면을 열 때는 `https://lemondkel.github.io/go/SLUG/?to=화면이름` 을 써요. GitHub Pages 는 없는 하위 경로에 404 를 주기 때문이에요. 앱은 아는 `to` 값만 열고 나머지는 첫 화면을 열어요.
- Android 의 `sha256` 은 업로드 키가 아니라 Play 앱 서명 키 지문이에요. 비어 있는 앱은 `assetlinks.json` 에 들어가지 않아요.
