"""
Gemini API를 사용하여 문제를 생성하는 클라이언트
사용자가 만든 Gemini Gems의 프롬프트를 활용합니다.
"""
import google.generativeai as genai
from typing import List, Dict
import config


class GeminiProblemGenerator:
    def __init__(self, api_key: str = None, system_prompt: str = None):
        """
        Gemini 문제 생성기 초기화
        
        Args:
            api_key: Gemini API 키 (없으면 config에서 가져옴)
            system_prompt: 시스템 프롬프트 (없으면 config에서 가져옴)
        """
        self.api_key = api_key or config.GEMINI_API_KEY
        if not self.api_key:
            raise ValueError("Gemini API 키가 설정되지 않았습니다. config.py에서 설정하세요.")
        
        genai.configure(api_key=self.api_key)
        # 시스템 프롬프트가 있으면 사용, 없으면 기본 모델 사용
        self.system_prompt = system_prompt or getattr(config, 'GEM_SYSTEM_PROMPT', None)
        
        # 시스템 프롬프트가 있으면 GenerationConfig에 포함
        if self.system_prompt:
            self.model = genai.GenerativeModel(
                'gemini-pro',
                system_instruction=self.system_prompt
            )
        else:
            self.model = genai.GenerativeModel('gemini-pro')
    
    def generate_problem(self, subject: str, grade: str, topic: str, difficulty: str = "중급") -> str:
        """
        단일 문제 생성 (중고등학생 대상)
        
        Args:
            subject: 과목 (예: 수학, 국어, 영어, 과학, 사회)
            grade: 학년 (예: 중1, 중2, 중3, 고1, 고2, 고3)
            topic: 주제 (예: 이차방정식, 문법, 화학반응식)
            difficulty: 난이도 (기초, 표준, 심화)
        
        Returns:
            생성된 문제 텍스트
        """
        # 중고등학생 대상 프롬프트
        prompt = f"""
        {grade} {subject} 문제를 생성해주세요.
        
        대상: 중고등학생
        주제: {topic}
        난이도: {difficulty}
        
        문제를 명확하고 이해하기 쉽게 작성해주세요.
        중고등학생 수준에 맞는 문제를 생성해주세요.
        문제만 작성하고 답안은 포함하지 마세요.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            raise Exception(f"문제 생성 중 오류 발생: {str(e)}")
    
    def generate_multiple_problems(self, count: int, subject: str, grade: str, topic: str, difficulty: str = "중급") -> List[str]:
        """
        여러 문제 생성
        
        Args:
            count: 생성할 문제 개수
            subject: 과목
            grade: 학년
            topic: 주제
            difficulty: 난이도
        
        Returns:
            생성된 문제 리스트
        """
        problems = []
        for i in range(count):
            try:
                problem = self.generate_problem(subject, grade, topic, difficulty)
                problems.append(problem)
                print(f"문제 {i+1}/{count} 생성 완료")
            except Exception as e:
                print(f"문제 {i+1} 생성 실패: {str(e)}")
                continue
        
        return problems

