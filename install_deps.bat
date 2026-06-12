@echo off
echo ========================================
echo 垃圾分类CNN系统 - 依赖安装
echo ========================================
echo.

echo [1/6] 安装TensorFlow...
py -3.11 -m pip install tensorflow==2.15.1
if errorlevel 1 (
    echo TensorFlow安装失败！
    pause
    exit /b 1
)
echo TensorFlow安装成功！
echo.

echo [2/6] 安装numpy...
py -3.11 -m pip install numpy==1.26.4
echo numpy安装成功！
echo.

echo [3/6] 安装matplotlib...
py -3.11 -m pip install matplotlib
echo matplotlib安装成功！
echo.

echo [4/6] 安装图像处理库...
py -3.11 -m pip install opencv-python pillow
echo 图像处理库安装成功！
echo.

echo [5/6] 安装机器学习工具...
py -3.11 -m pip install scikit-learn seaborn
echo 机器学习工具安装成功！
echo.

echo [6/6] 安装icrawler...
py -3.11 -m pip install icrawler
echo icrawler安装成功！
echo.

echo ========================================
echo 所有依赖安装完成！
echo.
echo 现在可以运行:
echo   py -3.11 garbage_classification.py
echo 或者双击 run.bat
echo ========================================
pause
