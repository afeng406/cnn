# 基于CNN的垃圾分类图像识别系统 (TensorFlow版)

## 项目概述
这是一个基于卷积神经网络（CNN）的垃圾分类图像识别系统，使用TensorFlow实现。可以自动识别四类垃圾：纸张、塑料、玻璃和金属。

## 环境要求
- **Python 3.10 - 3.11（推荐使用Python 3.11）**
- Windows / Linux / macOS
- 无需GPU，CPU即可运行

## 一、安装Python 3.11

由于您当前使用的是Python 3.14（TensorFlow尚不支持），需要先安装Python 3.11：

### 方法1：从官网下载（推荐）

1. 访问Python官网：https://www.python.org/downloads/
2. 下载 **Python 3.11.x**（推荐3.11.9或最新的3.11版本）
3. 运行安装程序，**重要：** 勾选 "Add Python to PATH"
4. 完成安装后，重启终端

### 方法2：使用pyenv（如果已安装）

```bash
pyenv install 3.11.9
pyenv global 3.11.9
```

### 验证Python 3.11安装

打开新的PowerShell窗口，运行：
```powershell
python --version
# 应该显示 Python 3.11.x
```

## 二、创建虚拟环境

```powershell
# 创建Python 3.11的虚拟环境
py -3.11 -m venv venv311

# 激活虚拟环境
.\venv311\Scripts\Activate.ps1
```

## 三、安装依赖

确保虚拟环境已激活（提示符前面有 (venv311)），然后运行：

```powershell
# 升级pip
python -m pip install --upgrade pip

# 安装所有依赖
pip install -r requirements.txt
```

或者分步安装：
```powershell
pip install tensorflow>=2.10.0,<2.16.0
pip install numpy>=1.23.0,<2.0.0
pip install matplotlib opencv-python pillow scikit-learn seaborn
```

## 四、数据集准备

请确保数据集按以下结构组织：
```
garbage_classification/
  dataset/
    train/
      paper/
        image1.jpg
        image2.jpg
        ...
      plastic/
      glass/
      metal/
    test/
      paper/
      plastic/
      glass/
      metal/
```

## 五、运行程序

确保虚拟环境已激活，然后运行：

```powershell
python garbage_classification.py
```

## 程序功能

1. 自动加载训练集和测试集
2. 构建轻量化CNN模型
3. 训练模型（20 epochs）
4. 评估模型性能
5. 保存训练好的模型
6. 绘制训练历史图表
7. 测试单张图像预测

## 输出文件

- `garbage_classification_model.h5` - 训练好的模型
- `training_history.png` - 训练准确率和损失曲线图

## 模型结构

- 输入：64x64x3 RGB图像
- 卷积层1：32个3x3滤波器，ReLU激活
- 最大池化层1：2x2
- 卷积层2：64个3x3滤波器，ReLU激活
- 最大池化层2：2x2
- Dropout：0.5
- 全连接层：128个神经元，ReLU激活
- 输出层：4个神经元（paper, plastic, glass, metal）

## 快速开始（完整流程）

```powershell
# 1. 创建虚拟环境
py -3.11 -m venv venv311

# 2. 激活虚拟环境
.\venv311\Scripts\Activate.ps1

# 3. 安装依赖
pip install -r requirements.txt

# 4. 准备数据集（确保按目录结构组织）

# 5. 运行程序
python garbage_classification.py
```

## 常见问题

### Q: 提示找不到py命令？
A: 使用完整路径：
```powershell
# 先找到Python 3.11的安装路径
where python

# 然后使用完整路径创建虚拟环境
C:\path\to\python3.11\python.exe -m venv venv311
```

### Q: 执行策略受限？
A: 如果无法激活虚拟环境，先执行：
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Q: 数据集在哪里？
A: 需要您自己准备垃圾分类数据集，按照上述目录结构组织。可以使用公开的垃圾分类数据集。

## 注意事项

1. **必须使用Python 3.10-3.11**，Python 3.12+对TensorFlow支持不完善
2. 确保已激活虚拟环境再运行程序
3. 数据集需要按指定目录结构组织
4. 训练时使用CPU即可，无需GPU
5. 第一次运行时会下载TensorFlow包（约200-500MB）
