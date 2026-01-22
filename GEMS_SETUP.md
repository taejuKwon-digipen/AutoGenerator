# Gemini Gems 설정 가이드

## 사용자가 만든 Gems를 사용하는 방법

### 1단계: Gems의 시스템 프롬프트 가져오기

1. [Gemini Gems](https://gemini.google.com/gem/1UWEeCqbU0KtB5px-vRJLh8p0frVMzl1R)에 접속하세요
2. Gems의 **설정(⚙️)** 또는 **편집** 버튼을 클릭하세요
3. **시스템 인스트럭션** 또는 **프롬프트** 섹션을 찾으세요
4. 해당 내용을 복사하세요

### 2단계: config.py에 프롬프트 추가

`config.py` 파일을 열고 `GEM_SYSTEM_PROMPT` 변수에 복사한 프롬프트를 붙여넣으세요:

```python
GEM_SYSTEM_PROMPT = """
여기에 Gems의 시스템 프롬프트를 붙여넣으세요
"""
```

### 3단계: 프로그램 실행

이제 프로그램을 실행하면 사용자가 만든 Gems의 프롬프트가 적용됩니다:

```bash
python main.py
```

## 참고사항

- Gems의 시스템 프롬프트가 없거나 공개되지 않은 경우, 기본 프롬프트가 사용됩니다
- 프롬프트를 수정하면 문제 생성 스타일이 변경됩니다
- 중고등학생 대상으로 최적화되어 있습니다

