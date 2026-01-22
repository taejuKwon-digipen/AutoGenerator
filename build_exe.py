"""
config_ui.py를 exe 파일로 빌드하는 스크립트
"""
import PyInstaller.__main__
import os

# PyInstaller 옵션 설정
options = [
    'config_ui.py',           # 빌드할 스크립트
    '--onefile',              # 단일 exe 파일로 생성
    '--windowed',             # 콘솔 창 숨기기 (GUI 앱)
    '--name=설정',            # exe 파일 이름
    '--clean',                # 빌드 전 임시 파일 정리
    '--noconfirm',           # 덮어쓰기 확인 없이 진행
]

# 빌드 실행
PyInstaller.__main__.run(options)

print("\n빌드 완료!")
print("dist 폴더에 '설정.exe' 파일이 생성되었습니다.")
print("이 exe 파일을 config.py와 같은 폴더에 두고 실행하세요.")

