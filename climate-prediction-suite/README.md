# 한반도 기후예측 통합 패키지

한반도 1개월·3개월 확률전망, 동아시아 기후인자 기여도, 여름철 9개 실험, GloSea6 예측 검증과 편의보정, 계절전망과 엘니뇨 보고서를 한 화면에서 조회합니다.

## Windows에서 시작하기

1. Git과 Python 3.11 이상을 설치합니다. Python 3.12를 권장합니다.
2. 이 브랜치의 ZIP을 풀고 climate-prediction-suite 폴더의 **setup.cmd**를 실행합니다. 첫 설치에는 인터넷과 가상환경을 포함해 1GB 이상의 여유 공간을 권장합니다.
3. [통합 화면](http://127.0.0.1:8766/)이 열리면 서버 창을 유지합니다. 종료는 Ctrl+C, 재실행은 **start.cmd**를 사용합니다.
4. **update.cmd**는 각 원본 브랜치의 최신 자료를 받고 기여도 화면을 재생성합니다. 완료 후 브라우저를 새로고침합니다. 수정한 원본 폴더가 있으면 해당 폴더 갱신을 중지합니다.

macOS와 Linux에서는 이 폴더에서 python3 install.py 실행 후 python3 serve.py --open 을 실행합니다. 갱신에는 python3 install.py --latest 를 사용합니다.

## 출처와 분석 범위

[sources.json](sources.json)에 [nalssi89](https://github.com/nalssi89)의 공개 저장소 7개와 객관기후예측 gh-pages 배포본의 URL, 브랜치, 최초 설치용 커밋을 기록했습니다. 원본 코드와 데이터는 첫 설치 시 직접 내려받습니다. 원본별 이용 조건과 출처를 확인하세요.

- objective_climate_outlook과 published 폴더에는 산출 코드와 발표 자료가 각각 들어갑니다.
- korea-climate-attribution은 최근 7일·30일, 반순·주·월의 장기 추세와 4개 인자 분석을 제공합니다. 잠정 기간에는 IFS가 포함됩니다.
- climate_index_attribution의 2026년 여름 분석은 별도 모형으로 최대 19개 인자를 사용합니다.
- Glosea6, glosea6-bias-correction-synthesis, seasonal_outlook, elnino_analysis는 원본에서 제공하는 검증 결과와 보고서를 표시합니다. 과거 보고서의 날짜는 그대로 유지됩니다.

## 선택 사항

화면 조회에는 API 키가 필요 없습니다. 원자료 재산출을 위한 추가 패키지는 설치 후 이 폴더에서 다음 명령으로 설치합니다.

    .venv\Scripts\python.exe -m pip install -r requirements.txt

analysis-env.cmd는 여름 분석 작업 폴더를 설정합니다. 신규 자료 수집에는 각 원본 README에서 지정한 CDS와 기상청 환경변수가 필요합니다. 인증키는 Git에 저장하지 마세요.
