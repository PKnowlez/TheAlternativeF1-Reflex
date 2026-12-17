@echo off
"%~dp0.venv\Scripts\python.exe" "%~dp0precompute_cache.py"
if errorlevel 1 exit /b 1
"%~dp0.venv\Scripts\reflex.exe" deploy --no-interactive --exclude-from-backend assets --exclude-from-backend .photoshop_sources --exclude-from-backend .scratch %*

