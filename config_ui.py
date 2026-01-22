"""
설정 UI - 학원 이름과 출력 디렉토리 설정
"""
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import re
import sys


class ConfigUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("설정")
        self.root.geometry("400x150")
        self.root.resizable(False, False)
        
        # 현재 설정값 읽기
        self.load_config()
        
        # UI 구성
        self.create_widgets()
        
    def load_config(self):
        """config.py에서 현재 설정값 읽기"""
        self.academy_name = "학원 이름"
        self.output_dir = "output"
        
        try:
            # exe로 실행될 때를 대비해 실행 파일 위치 기준으로 config.py 찾기
            if getattr(sys, 'frozen', False):
                # PyInstaller로 빌드된 경우
                base_path = os.path.dirname(sys.executable)
            else:
                # 일반 Python 스크립트로 실행되는 경우
                base_path = os.path.dirname(os.path.abspath(__file__))
            
            config_path = os.path.join(base_path, "config.py")
            
            if os.path.exists(config_path):
                with open(config_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    
                # ACADEMY_NAME 추출
                match = re.search(r'ACADEMY_NAME\s*=\s*["\']([^"\']+)["\']', content)
                if match:
                    self.academy_name = match.group(1)
                
                # OUTPUT_DIR 추출
                match = re.search(r'OUTPUT_DIR\s*=\s*["\']([^"\']+)["\']', content)
                if match:
                    self.output_dir = match.group(1)
        except Exception as e:
            print(f"설정 파일 읽기 오류: {e}")
    
    def create_widgets(self):
        """UI 위젯 생성"""
        # 학원 이름 입력
        tk.Label(self.root, text="학원 이름:", font=("맑은 고딕", 10)).grid(
            row=0, column=0, padx=10, pady=10, sticky="w"
        )
        self.academy_entry = tk.Entry(self.root, width=30, font=("맑은 고딕", 10))
        self.academy_entry.insert(0, self.academy_name)
        self.academy_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        
        # 출력 디렉토리 입력
        tk.Label(self.root, text="출력 디렉토리:", font=("맑은 고딕", 10)).grid(
            row=1, column=0, padx=10, pady=10, sticky="w"
        )
        
        dir_frame = tk.Frame(self.root)
        dir_frame.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        
        self.dir_entry = tk.Entry(dir_frame, width=25, font=("맑은 고딕", 10))
        self.dir_entry.insert(0, self.output_dir)
        self.dir_entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        tk.Button(
            dir_frame, 
            text="찾아보기", 
            command=self.browse_directory,
            font=("맑은 고딕", 9),
            width=8
        ).pack(side=tk.LEFT, padx=(5, 0))
        
        # 저장 버튼
        tk.Button(
            self.root,
            text="저장",
            command=self.save_config,
            font=("맑은 고딕", 10),
            bg="#4CAF50",
            fg="white",
            width=10,
            height=1
        ).grid(row=2, column=0, columnspan=2, pady=15)
        
        # 그리드 가중치 설정
        self.root.columnconfigure(1, weight=1)
    
    def browse_directory(self):
        """디렉토리 선택 대화상자"""
        directory = filedialog.askdirectory(
            title="출력 디렉토리 선택",
            initialdir=self.output_dir if os.path.exists(self.output_dir) else "."
        )
        if directory:
            self.dir_entry.delete(0, tk.END)
            self.dir_entry.insert(0, directory)
    
    def save_config(self):
        """설정을 config.py에 저장"""
        academy_name = self.academy_entry.get().strip()
        output_dir = self.dir_entry.get().strip()
        
        if not academy_name:
            messagebox.showwarning("경고", "학원 이름을 입력해주세요.")
            return
        
        if not output_dir:
            messagebox.showwarning("경고", "출력 디렉토리를 입력해주세요.")
            return
        
        try:
            # exe로 실행될 때를 대비해 실행 파일 위치 기준으로 config.py 찾기
            if getattr(sys, 'frozen', False):
                # PyInstaller로 빌드된 경우
                base_path = os.path.dirname(sys.executable)
            else:
                # 일반 Python 스크립트로 실행되는 경우
                base_path = os.path.dirname(os.path.abspath(__file__))
            
            config_path = os.path.join(base_path, "config.py")
            
            if os.path.exists(config_path):
                with open(config_path, "r", encoding="utf-8") as f:
                    lines = f.readlines()
            else:
                messagebox.showerror("오류", f"config.py 파일을 찾을 수 없습니다.\n경로: {config_path}")
                return
            
            # 각 줄을 확인하며 업데이트
            updated = False
            for i, line in enumerate(lines):
                # ACADEMY_NAME 업데이트
                if re.match(r'^\s*ACADEMY_NAME\s*=', line):
                    # 주석 부분 보존
                    comment_match = re.search(r'#.*$', line)
                    comment = comment_match.group(0) if comment_match else "  # 학원 이름을 여기에 입력하세요"
                    lines[i] = f'ACADEMY_NAME = "{academy_name}"{comment}\n'
                    updated = True
                # OUTPUT_DIR 업데이트
                elif re.match(r'^\s*OUTPUT_DIR\s*=', line):
                    # 주석 부분 보존
                    comment_match = re.search(r'#.*$', line)
                    comment = comment_match.group(0) if comment_match else "  # 출력 파일이 저장될 디렉토리"
                    lines[i] = f'OUTPUT_DIR = "{output_dir}"{comment}\n'
                    updated = True
            
            # 파일 저장
            with open(config_path, "w", encoding="utf-8") as f:
                f.writelines(lines)
            
            messagebox.showinfo("완료", "설정이 저장되었습니다.")
            self.root.destroy()
            
        except Exception as e:
            import traceback
            error_msg = f"설정 저장 중 오류가 발생했습니다:\n{str(e)}\n\n{traceback.format_exc()}"
            messagebox.showerror("오류", error_msg)
    
    def run(self):
        """UI 실행"""
        self.root.mainloop()


if __name__ == "__main__":
    app = ConfigUI()
    app.run()

