# 문제 제작 자동화 프로그램

Gemini Gems API를 사용하여 문제를 자동으로 생성하고, 한글 파일 형식으로 저장하는 프로그램입니다.

## 기능

- Gemini Gems API를 통한 문제 자동 생성
- 한글 파일(.docx) 형식으로 저장
- 상단에 학원 이름 표시
- 양쪽 분할 레이아웃으로 문제 배치

## 설치 방법

1. 필요한 패키지 설치:
```bash
pip install -r requirements.txt
```

2. `config.py` 파일에서 설정:
   - `ACADEMY_NAME`: 학원 이름 입력
   - `GEMINI_API_KEY`: Gemini API 키 입력
   - `OUTPUT_DIR`: 출력 파일 저장 디렉토리 (기본값: output)

## 사용 방법

```bash
python main.py
```

프로그램을 실행하면 다음 정보를 입력하라는 메시지가 나타납니다:
- 과목 (예: 수학, 국어, 영어)
- 학년 (예: 초등 3학년, 중등 1학년)
- 주제 (예: 분수의 덧셈, 문법)
- 난이도 (초급/중급/고급)
- 생성할 문제 개수
- 반 이름 (선택사항)

생성된 파일은 `output` 디렉토리에 저장됩니다.

## 파일 구조

- `main.py`: 메인 실행 스크립트
- `gemini_client.py`: Gemini API 클라이언트
- `hwp_generator.py`: 한글 파일 생성기
- `config.py`: 설정 파일
- `requirements.txt`: 필요한 패키지 목록

## 주의사항

- Gemini API 키가 필요합니다. [Google AI Studio](https://makersuite.google.com/app/apikey)에서 발급받을 수 있습니다.
- 생성된 파일은 Word 형식(.docx)이며, 한글 프로그램에서 열 수 있습니다.

