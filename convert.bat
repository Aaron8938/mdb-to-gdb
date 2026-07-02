@echo off
chcp 936 >nul
echo.
echo ========================================
echo   mdb / gdb 互转工具
echo   基于 ArcMap 10.8 arcpy
echo ========================================
echo.
set /p input_path=请输入 mdb 或 gdb 完整路径:
if "%input_path%"=="" (
    echo 路径不能为空
    pause
    exit /b 1
)
if not exist "%input_path%" (
    echo 输入路径不存在: %input_path%
    pause
    exit /b 1
)
echo.
echo 开始转换...
set PYTHON="C:\Python27\ArcGIS10.8\python.exe"
if not exist %PYTHON% (
    echo 错误：找不到 Python: %PYTHON%
    pause
    exit /b 1
)
%PYTHON% "%~dp0mdb_gdb_converter.py" "%input_path%"
set EXIT_CODE=%errorlevel%
if %EXIT_CODE% neq 0 (
    echo 转换失败，请查看日志: %~dp0convert_log.txt
) else (
    echo 转换完成
)
echo.
pause