"""
문제 제작 자동화 메인 스크립트
Gemini Gems를 사용하여 문제를 생성하고 한글 파일로 저장합니다.
"""
from gemini_client import GeminiProblemGenerator
from hwp_generator import HWPGenerator
import config
from datetime import datetime


def main():
    """메인 함수"""
    print("=" * 50)
    print("문제 제작 자동화 프로그램")
    print("=" * 50)
    
    # 사용자 입력 받기 (중고등학생 대상)
    print("\n문제 생성 정보를 입력하세요 (중고등학생 대상):")
    print("학년 예시: 중1, 중2, 중3, 고1, 고2, 고3")
    subject = input("과목 (예: 수학, 국어, 영어, 과학, 사회): ").strip()
    grade = input("학년 (예: 중1, 중2, 중3, 고1, 고2, 고3): ").strip()
    topic = input("주제 (예: 이차방정식, 문법, 화학반응식): ").strip()
    difficulty = input("난이도 (기초/표준/심화, 기본값: 표준): ").strip() or "표준"
    count = int(input("생성할 문제 개수: ").strip() or "10")
    class_name = input("반 이름 (선택사항): ").strip()
    
    try:
        # Gemini 문제 생성기 초기화
        print("\n문제 생성 중...")
        generator = GeminiProblemGenerator()
        
        # 문제 생성
        problems = generator.generate_multiple_problems(
            count=count,
            subject=subject,
            grade=grade,
            topic=topic,
            difficulty=difficulty
        )
        
        if not problems:
            print("생성된 문제가 없습니다.")
            return
        
        print(f"\n총 {len(problems)}개의 문제가 생성되었습니다.")
        
        # 한글 파일 생성
        print("\n한글 파일 생성 중...")
        hwp_gen = HWPGenerator()
        hwp_gen.add_header()
        hwp_gen.add_problems_two_column(problems, class_name)
        
        # 파일명 생성
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"문제_{subject}_{grade}_{timestamp}.docx"
        
        # 파일 저장
        filepath = hwp_gen.save(filename)
        
        print("\n" + "=" * 50)
        print("완료!")
        print(f"생성된 파일: {filepath}")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n오류 발생: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

