@echo off
echo ========================================
echo 垃圾分类CNN系统 - 快速设置
echo ========================================
echo.

echo [1/4] 检查Python 3.11...
py -3.11 --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python 3.11
    echo.
    echo 请先从以下地址下载并安装Python 3.11:
    echo https://www.python.org/downloads/
    echo.
    echo 安装时请勾选 "Add Python to PATH"
    pause
    exit /b 1
)

py -3.11 --version
echo Python 3.11 检查通过！
echo.

echo [2/4] 创建虚拟环境...
if exist venv311 (
    echo 虚拟环境已存在，跳过创建
) else (
    py -3.11 -m venv venv311
    if errorlevel 1 (
        echo 错误: 创建虚拟环境失败
        pause
        exit /b 1
    )
    echo 虚拟环境创建成功！
)
echo.

echo [3/4] 激活虚拟环境并安装依赖...
call venv311\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo 错误: 安装依赖失败
    pause
    exit /b 1
)
echo 依赖安装成功！
echo.

echo [4/4] 完成！
echo ========================================
echo 设置完成！
echo.
echo 接下来请:
echo 1. 确保数据集按目录结构组织
echo 2. 运行: .\venv311\Scripts\activate.bat
echo 3. 然后运行: python garbage_classification.py
echo ========================================
echo.
pause
