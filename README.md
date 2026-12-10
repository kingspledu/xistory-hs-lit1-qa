# 자이스토리 고등 국어 문학 독해 1 · 문단·행별 이해 문답집

**라이브 학습 웹페이지**: https://kingspledu.github.io/xistory-hs-lit1-qa/  
**재현 가이드 & 리소스 웹페이지**: https://kingspledu.github.io/xistory-hs-lit1-qa/reproduce.html

> 연계 프로젝트: 『자이스토리 3권 문학독해 문학용어』 문답집 → https://kingspledu.github.io/xistory-lit3-qa/

---

## 프로젝트 개요

『자이스토리 고등국어 문학독해 1』 본문(Part Ⅰ~Ⅳ, p.10~171)과 『해설편』(p.2~189)의 학습 내용을 문단·행별 이해 질답, 상징·함축 질답, 기출 문항 상세 해설, 해설편 심화 문답으로 구조화해 정적 웹 앱(GitHub Pages)으로 공개 배포한 프로젝트입니다.

### 최종 구축 통계
- **총 142페이지 / 354개 문단·섹션 / 804개 문답**
  - `일반` (문단별 이해): 264개
  - `교재 문항` (정답 + `[왜 정답?]`/`[왜 오답?]` 상세 해설): 228개
  - `해설편 심화` (입체 첨삭·`이것이 핵심!`·전체 줄거리·오답 함정): 140개 *(인디고 전용 카드로 시각적 분리)*
  - `행별 이해` (시 행·연별 이해): 95개
  - `상징·함축` (상징적·함축적 의미): 77개

---

## 디렉터리 구조

```text
xistory-hs-lit1-qa/
├── index.html               # 메인 학습 웹 앱 (검색·파트/유형/출처 필터·정답 토글·학습 체크)
├── reproduce.html           # 전체 작업 내역 & 재현 가이드/리소스 웹페이지
├── app.js                   # 클라이언트 렌더링 & 필터·로컬스토리지 상태 관리
├── style.css                # 에메랄드(본문) / 인디고(해설편 심화) 이중 테마 스타일
├── requirements.txt         # Python 의존성 (PyMuPDF)
├── .gitignore               # 원본 PDF·스캔 JPEG 제외 규칙
├── data/
│   ├── manifest.json        # 전체 페이지 메타·통계 매니페스트 (자동 생성)
│   └── pages/
│       └── p010.json ~ p171.json  # 페이지별 문단·문답 JSON (142개)
├── docs/
│   ├── schema.json          # 페이지 JSON 공식 스키마
│   ├── authoring-guide.md   # 문답 작성 5대 원칙 & 재현 프롬프트 템플릿
│   └── WORKLOG.md           # 전체 구축 이력 및 통계 기록
└── scripts/
    ├── render_pdf.py        # 로컬 스캔 PDF → JPEG 페이지 렌더링 CLI
    ├── exp_helper.py        # 해설편 심화 문답(source="explanation") 병합 헬퍼
    ├── audit_qa.py          # 전체 JSON 무결성·스키마·누락 전수 감사 스크립트
    ├── build_manifest.py    # data/manifest.json 자동 빌드 스크립트
    ├── publish.ps1          # Windows PowerShell 원클릭 빌드·커밋·배포 스크립트
    └── publish.sh           # macOS/Linux 원클릭 검증·빌드·커밋·배포 스크립트
```

---

## 로컬 실행 및 재현 방법

### 1. 저장소 클론 및 로컬 웹 서버 확인
```bash
git clone https://github.com/kingspledu/xistory-hs-lit1-qa.git
cd xistory-hs-lit1-qa
python -m http.server 8000
# 브라우저에서 http://localhost:8000 및 http://localhost:8000/reproduce.html 열기
```

### 2. 새 교재(또는 해설편) PDF로 재현하기
```bash
# 1) Python 의존성 설치
pip install -r requirements.txt

# 2) 보유한 로컬 PDF를 이미지로 렌더링 (저장소에 커밋되지 않음)
python scripts/render_pdf.py "/path/to/book.pdf" --out rendered_pages/main --dpi 115 --prefix p
python scripts/render_pdf.py "/path/to/answer.pdf" --out rendered_pages/ans --dpi 115 --prefix ans_p

# 3) docs/schema.json 및 docs/authoring-guide.md에 따라 data/pages/pXXX.json 작성/병합

# 4) 전수 품질 감사 및 매니페스트 빌드
python scripts/audit_qa.py
python scripts/build_manifest.py

# 5) GitHub Pages 배포 (Windows PowerShell / macOS·Linux)
powershell -ExecutionPolicy Bypass -File scripts/publish.ps1 -Message "Update pages"
# 또는: bash scripts/publish.sh "Update pages"
```

---

## 저작권 안내
상업 교재의 원본 PDF 및 스캔 이미지는 저작권 보호를 위해 본 공개 저장소에 포함되어 있지 않습니다. 본 저장소는 학습용으로 재구성한 문답 JSON 데이터와 오픈소스 웹 뷰어 및 재현 파이프라인만 제공합니다.
