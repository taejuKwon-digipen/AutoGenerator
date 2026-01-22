@echo off
chcp 65001 >nul
echo PyInstaller 설치 중...
python -m pip install pyinstaller

echo.
echo exe 파일 빌드 중...
python -m PyInstaller --onefile --windowed --name=설정 config_ui.py

echo.
echo 빌드 완료!
echo dist 폴더에 '설정.exe' 파일이 생성되었습니다.
echo 이 exe 파일을 config.py와 같은 폴더에 두고 실행하세요.
pause

