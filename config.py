# 설정 파일
ACADEMY_NAME = "학원 이름"  # 학원 이름을 여기에 입력하세요
GEMINI_API_KEY = "AIzaSyBW_cp9xjOquLs07ZrQ_cCy0B9MVrL4LGw"  # Gemini API 키를 여기에 입력하세요
OUTPUT_DIR = "output"  # 출력 파일이 저장될 디렉토리

# Gemini Gems 시스템 프롬프트 (사용자가 만든 Gems의 프롬프트를 여기에 입력하세요)
# Gems의 "설정" 또는 "시스템 인스트럭션"에 있는 내용을 복사해서 붙여넣으세요
GEM_SYSTEM_PROMPT = """
당신은 중고등학생을 위한 문제 제작 전문가입니다.
교육과정에 맞는 정확하고 명확한 문제를 생성합니다.
문제는 중고등학생 수준에 맞게 작성하며, 답안은 포함하지 않습니다.
"""

# 중고등학생 대상 기본 설정
TARGET_GRADE_LEVEL = "중고등학생"  # 중고등학생 대상
