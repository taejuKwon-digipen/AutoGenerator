"""
한글 파일 생성기 - 상단에 학원명, 양쪽 분할 레이아웃으로 문제 배치
"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from typing import List
import os
import config


class HWPGenerator:
    def __init__(self, academy_name: str = None):
        """
        한글 파일 생성기 초기화
        
        Args:
            academy_name: 학원 이름 (없으면 config에서 가져옴)
        """
        self.academy_name = academy_name or config.ACADEMY_NAME
        self.document = Document()
        self._setup_document()
    
    def _setup_document(self):
        """문서 기본 설정"""
        # 한글 폰트 설정
        self._set_fonts()
        # 페이지 여백 설정
        sections = self.document.sections
        for section in sections:
            section.top_margin = Inches(0.5)
            section.bottom_margin = Inches(0.5)
            section.left_margin = Inches(0.5)
            section.right_margin = Inches(0.5)
    
    def _set_fonts(self):
        """한글 폰트 설정"""
        style = self.document.styles['Normal']
        font = style.font
        font.name = '맑은 고딕'
        font.size = Pt(11)
        # 한글 폰트 설정
        style.element.rPr.rFonts.set(qn('w:eastAsia'), '맑은 고딕')
    
    def add_header(self):
        """상단에 학원 이름 추가"""
        # 학원 이름 헤더
        header_para = self.document.add_paragraph()
        header_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        header_run = header_para.add_run(self.academy_name)
        header_run.font.size = Pt(18)
        header_run.font.bold = True
        header_run.font.color.rgb = RGBColor(0, 0, 0)
        
        # 구분선 추가
        line_para = self.document.add_paragraph()
        line_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        line_run = line_para.add_run("─" * 50)
        line_run.font.size = Pt(10)
        
        # 빈 줄 추가
        self.document.add_paragraph()
    
    def add_problems_two_column(self, problems: List[str], class_name: str = ""):
        """
        양쪽 분할 레이아웃으로 문제 추가
        
        Args:
            problems: 문제 리스트
            class_name: 반 이름 (선택사항)
        """
        if class_name:
            # 반 이름 추가
            class_para = self.document.add_paragraph()
            class_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
            class_run = class_para.add_run(f"반: {class_name}")
            class_run.font.size = Pt(12)
            class_run.font.bold = True
            self.document.add_paragraph()
        
        # 문제를 두 개씩 묶어서 양쪽에 배치
        for i in range(0, len(problems), 2):
            # 테이블 생성 (2열)
            table = self.document.add_table(rows=1, cols=2)
            table.style = 'Table Grid'
            
            # 첫 번째 문제 (왼쪽)
            cell1 = table.rows[0].cells[0]
            cell1.width = Inches(3.5)
            p1 = cell1.paragraphs[0]
            p1.add_run(f"문제 {i+1}").font.bold = True
            p1.add_run(f"\n{problems[i]}")
            p1.paragraph_format.space_after = Pt(6)
            
            # 두 번째 문제 (오른쪽) - 문제가 홀수 개일 경우
            if i + 1 < len(problems):
                cell2 = table.rows[0].cells[1]
                cell2.width = Inches(3.5)
                p2 = cell2.paragraphs[0]
                p2.add_run(f"문제 {i+2}").font.bold = True
                p2.add_run(f"\n{problems[i+1]}")
                p2.paragraph_format.space_after = Pt(6)
            
            # 문제 사이 간격
            self.document.add_paragraph()
    
    def save(self, filename: str):
        """
        파일 저장
        
        Args:
            filename: 저장할 파일명 (확장자 포함)
        """
        output_dir = config.OUTPUT_DIR
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        filepath = os.path.join(output_dir, filename)
        self.document.save(filepath)
        print(f"파일이 저장되었습니다: {filepath}")
        return filepath

