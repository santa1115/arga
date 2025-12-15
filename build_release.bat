@echo off
echo Building ARGA Release...
pip install pyinstaller
pyinstaller --onefile --name ARGA --noconfirm --clean main.py
echo Build Complete. Check dist/ARGA.exe
pause
