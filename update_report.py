# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt

# 读取原文档
doc = Document(r'C:\Users\阿锋\Desktop\基于CNN的垃圾分类图像识别算法实践报告.docx')

# 存储所有段落
paragraphs_content = []
for para in doc.paragraphs:
    paragraphs_content.append(para.text)

# 创建新文档
new_doc = Document()

# 设置默认样式
style = new_doc.styles['Normal']
style.font.name = '宋体'
style.font.size = Pt(12)

# 定义各部分新内容

section1_new = """随着城市化进程的不断加快和经济的持续发展，生活垃圾产生量呈现出爆发式增长态势，传统人工垃圾分类方式效率低、成本高，难以满足现代城市管理需求。垃圾分类对环境保护和资源回收利用具有重要意义，准确的垃圾识别是智能分拣系统的核心环节。

本实践的核心目标是设计基于深度学习的垃圾分类算法模型，能够准确识别纸张、塑料、玻璃、金属四类常见垃圾，测试集准确率达到80%以上。通过构建轻量化CNN模型，兼顾识别准确率和运行效率，使其具备实际应用潜力，为智能垃圾分类设备提供算法支持。智能垃圾分拣系统通过计算机视觉和深度学习技术，能够自动识别垃圾的材质和类型并驱动机械装置完成精确分拣，大幅提高分拣效率和质量，降低人工成本。"""

section2_new = """本实践选用Python作为主要编程语言，Python具有简洁清晰的语法风格和丰富强大的第三方库支持，在科学计算和深度学习领域应用广泛。深度学习框架选用TensorFlow 2.x，它是Google开发的开源机器学习框架，提供了Keras高级API，便于快速搭建和训练神经网络模型。

核心算法采用卷积神经网络（CNN），CNN是图像处理领域的经典算法，通过卷积层自动提取图像特征，池化层降低特征维度，全连接层完成分类任务，特别适合图像识别场景。

数据集采用自制垃圾分类数据集，按类别组织为train和test两个子集，分别包含纸张、塑料、玻璃、金属四类垃圾图像，训练集用于模型学习，测试集用于评估模型性能，数据集各类别样本数量相对均衡。

此外，还使用了NumPy进行数值计算，Matplotlib绘制训练曲线，OpenCV处理图像，scikit-learn生成分类报告，这些工具共同构成了完整的深度学习实践环境。"""

section3_new = """本节详细阐述垃圾分类算法的设计原理与具体实现方案。

1. 算法原理

卷积神经网络（CNN）是专门用于处理图像等网格结构数据的深度学习模型。CNN通过卷积操作自动提取图像特征，避免了手动设计特征的繁琐过程，大幅提高了模型在复杂视觉任务上的性能。CNN主要由卷积层、池化层和全连接层组成：卷积层使用多个可学习的滤波器在输入图像上滑动，提取局部特征；池化层对特征图进行空间降采样，保留主要特征；全连接层将提取的高级特征映射到类别空间，通过Softmax激活函数输出各类别的概率分布。本实践采用4个卷积块逐步递进的架构设计，从浅层的边缘特征提取逐步深入到深层的语义特征学习。

2. 实现步骤

数据预处理：将所有图像统一缩放至64×64像素，像素值归一化至[0,1]区间。训练集采用数据增强技术，包括随机旋转（±15°）、随机平移、水平翻转、随机缩放等，有效扩充训练样本多样性，防止模型过拟合。测试集仅做归一化处理。

模型搭建：使用TensorFlow/Keras构建Sequential序列模型，包含4个卷积块（分别具有32、64、128、256个3×3滤波器），每个卷积块包含卷积层、批归一化层和最大池化层。全连接层依次为Flatten层、Dropout(0.5)、256神经元全连接层、Dropout(0.5)、4神经元Softmax输出层。

训练调优：使用Adam优化器（初始学习率0.001）和sparse_categorical_crossentropy损失函数。配置EarlyStopping回调（监控验证集准确率，耐心值15）防止过拟合；配置ReduceLROnPlateau回调（监控验证集损失，衰减因子0.5，耐心值8）动态调整学习率。训练批次大小16，最大训练轮数80。

3. 核心代码片段

```python
model = models.Sequential([
    layers.Conv2D(32, (3,3), activation='relu', input_shape=INPUT_SHAPE),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2,2)),
    layers.Conv2D(64, (3,3), activation='relu'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2,2)),
    layers.Conv2D(128, (3,3), activation='relu'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2,2)),
    layers.Conv2D(256, (3,3), activation='relu'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2,2)),
    layers.Flatten(),
    layers.Dropout(0.5),
    layers.Dense(256, activation='relu'),
    layers.Dropout(0.5),
    layers.Dense(4, activation='softmax')
])

history = model.fit(train_generator, epochs=EPOCHS, validation_data=test_generator,
    callbacks=[EarlyStopping(patience=15), ReduceLROnPlateau(factor=0.5, patience=8)])
```"""

# 定义各部分的标识
sections = {
    "一、背景与目标": section1_new,
    "二、相关技术与工具准备": section2_new,
    "三、算法设计与实现": section3_new,
}

current_section = None

for para_text in paragraphs_content:
    if para_text.strip() == "":
        new_doc.add_paragraph()
        continue

    if para_text in sections:
        current_section = para_text
        new_doc.add_paragraph(para_text)
    elif current_section in sections:
        if para_text == current_section:
            continue
        if para_text.startswith("四、") or para_text.startswith("参考文献："):
            current_section = None
            new_doc.add_paragraph(para_text)
    elif para_text.startswith("四、") or para_text.startswith("五、") or para_text.startswith("六、") or \
         para_text.startswith("参考文献：") or para_text.startswith("[1]") or \
         para_text.startswith("关键字："):
        new_doc.add_paragraph(para_text)
    else:
        new_doc.add_paragraph(para_text)

# 保存到项目目录
new_doc.save(r'c:\Users\阿锋\Desktop\111\garbage_classification\updated_report.docx')
print("实验报告已保存为：c:\\Users\\阿锋\\Desktop\\111\\garbage_classification\\updated_report.docx")

# 验证字数
print("\n各部分字数统计（不含标点和空格）：")
s1 = len(section1_new.replace('\n', '').replace(' ', ''))
s2 = len(section2_new.replace('\n', '').replace(' ', ''))
s3_text = section3_new.split('```python')[0].replace('\n', '').replace(' ', '')
s3_code = section3_new.split('```python')[1].split('```')[0].replace('\n', '').replace(' ', '') if '```python' in section3_new else ''
print(f"一、背景与目标：约 {s1} 字（目标300-400字）")
print(f"二、相关技术与工具准备：约 {s2} 字（目标400-500字）")
print(f"三、算法设计与实现：约 {len(s3_text)} 字正文 + {len(s3_code)} 字代码")
