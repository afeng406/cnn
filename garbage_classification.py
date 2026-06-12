import os
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models, optimizers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from sklearn.metrics import confusion_matrix, classification_report
import matplotlib.pyplot as plt
import cv2
import platform

if platform.system() == 'Windows':
    plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
else:
    plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 配置参数
CLASS_NAMES = ['paper', 'plastic', 'glass', 'metal']
IMAGE_SIZE = (64, 64)
INPUT_SHAPE = (64, 64, 3)
BATCH_SIZE = 16
EPOCHS = 80  
LEARNING_RATE = 0.001 


def load_data(data_dir='dataset'):
    """
    加载并预处理数据集
    使用ImageDataGenerator实现数据增强和归一化
    """
    # 训练集数据增强
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=15,
        width_shift_range=0.1,
        height_shift_range=0.1,
        horizontal_flip=True,
        zoom_range=0.1,
        #brightness_range=[0.8, 1.2],
        #shear_range=10
    )
    
    # 测试集仅归一化
    test_datagen = ImageDataGenerator(rescale=1./255)
    
    # 加载训练集
    train_generator = train_datagen.flow_from_directory(
        os.path.join(data_dir, 'train'),
        target_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='sparse'
    )
    
    # 加载测试集
    test_generator = test_datagen.flow_from_directory(
        os.path.join(data_dir, 'test'),
        target_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='sparse',
        shuffle=False
    )
    
    return train_generator, test_generator


def build_model():
    """
    稳定版CNN（专为64x64图像设计）
    """
    model = models.Sequential([
        # 第一个卷积块
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=INPUT_SHAPE),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),

        # 第二个卷积块
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),

        # 第三个卷积块
        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),

        # 第四个卷积块
        layers.Conv2D(256, (3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),

        # 全连接层
        layers.Flatten(),
        layers.Dropout(0.5),
        layers.Dense(256, activation='relu'),
        layers.Dropout(0.5),
        layers.Dense(4, activation='softmax')
    ])

    # 编译模型
    model.compile(
        optimizer=optimizers.Adam(learning_rate=LEARNING_RATE),
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )

    model.summary()
    return model


def train_model(model, train_generator, test_generator):
    """
    训练CNN模型
    保存训练历史和训练好的模型
    """
    # 配置EarlyStopping回调
    early_stopping = EarlyStopping(
        monitor='val_accuracy',
        patience=15,
        restore_best_weights=True,
        verbose=1
    )
    
    # 配置ReduceLROnPlateau学习率调度器
    reduce_lr = ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=8,
        min_lr=1e-7,
        verbose=1
    )
    
    # 训练模型，应用回调
    history = model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=test_generator,
        callbacks=[early_stopping, reduce_lr]
    )
    
    # 保存模型
    model.save('garbage_classification_model.h5')
    return history


def evaluate_model(model, test_generator):
    """
    在测试集上评估模型性能
    输出准确率和分类报告
    """
    # 计算测试集准确率
    test_loss, test_acc = model.evaluate(test_generator, verbose=0)
    print(f'\n测试集准确率: {test_acc:.4f}')
    
    # 获取预测结果
    y_pred = np.argmax(model.predict(test_generator), axis=1)
    y_true = test_generator.classes
    
    # 输出分类报告
    print('\n分类报告:')
    print(classification_report(y_true, y_pred, target_names=CLASS_NAMES))
    
    return test_acc


def plot_training_history(history):
    """
    绘制训练历史曲线
    包括准确率和损失曲线
    """
    plt.figure(figsize=(12, 4))
    
    # 准确率曲线
    plt.subplot(1, 2, 1)
    plt.plot(history.history['accuracy'], label='train_acc')
    plt.plot(history.history['val_accuracy'], label='val_acc')
    plt.title('Model Accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.legend()
    
    # 损失曲线
    plt.subplot(1, 2, 2)
    plt.plot(history.history['loss'], label='train_loss')
    plt.plot(history.history['val_loss'], label='val_loss')
    plt.title('Model Loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()
    
    plt.tight_layout()
    plt.savefig('training_history.png')
    plt.close()
    print('训练历史图表已保存: training_history.png')


def predict_image(model, image_path):
    """
    对单张图像进行预测
    返回预测类别和置信度
    """
    # 加载并预处理图像
    img = cv2.imread(image_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, IMAGE_SIZE)
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    
    # 进行预测
    predictions = model.predict(img, verbose=0)
    predicted_class = CLASS_NAMES[np.argmax(predictions[0])]
    confidence = np.max(predictions[0])
    
    return predicted_class, confidence


def main():
    """
    主函数，执行完整流程
    """
    print('=' * 60)
    print('基于CNN的垃圾分类图像识别系统 (TensorFlow版)')
    print('=' * 60)
    
    # 检查数据集目录是否存在
    if not os.path.exists('dataset'):
        print('\n警告: 未找到 dataset 目录!')
        print('请确保数据集按以下结构组织:')
        print('dataset/')
        print('  train/')
        print('    paper/')
        print('    plastic/')
        print('    glass/')
        print('    metal/')
        print('  test/')
        print('    paper/')
        print('    plastic/')
        print('    glass/')
        print('    metal/')
        return
    
    # 步骤1: 加载数据
    print('\n[1/6] 加载数据...')
    train_generator, test_generator = load_data()
    
    # 步骤2: 构建模型
    print('\n[2/6] 构建CNN模型...')
    model = build_model()
    
    # 步骤3: 训练模型
    print('\n[3/6] 开始训练模型...')
    history = train_model(model, train_generator, test_generator)
    
    # 步骤4: 评估模型
    print('\n[4/6] 评估模型...')
    evaluate_model(model, test_generator)
    
    # 步骤5: 绘制训练历史
    print('\n[5/6] 绘制训练历史...')
    plot_training_history(history)
    
    # 步骤6: 测试单张图像预测
    print('\n[6/6] 测试单张图像预测...')
    sample_image = 'test.jpg'
    if os.path.exists(sample_image):
        predicted_class, confidence = predict_image(model, sample_image)
        print(f'\n预测图像: {sample_image}')
        print(f'预测类别: {predicted_class}')
        print(f'置信度: {confidence:.4f}')
    
    print('\n' + '=' * 60)
    print('程序执行完成!')
    print('模型已保存: garbage_classification_model.h5')
    print('训练历史图表已保存: training_history.png')
    print('=' * 60)


if __name__ == '__main__':
    main()