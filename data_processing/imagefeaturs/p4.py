import os
import json
import torch
import numpy as np
from sklearn.metrics import accuracy_score, recall_score, f1_score, roc_curve, auc, classification_report
from PIL import Image
from torchvision import transforms
import matplotlib.pyplot as plt
from model import convnext_tiny as create_model
from sklearn.model_selection import train_test_split


def main():
    # 设置设备（GPU 或 CPU）
    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
    print(f"Using {device} device.")

    # 定义多分类相关参数
    num_classes = 4  # 更新为4个类别
    img_size = 224

    data_transform = transforms.Compose([
        transforms.Resize(int(img_size * 1.14)),
        transforms.CenterCrop(img_size),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])

    # 读取图片文件夹
    img_folder = "./data/新建文件夹2_images"  # 文件夹路径
    assert os.path.exists(img_folder), f"Folder: '{img_folder}' does not exist."

    image_paths = []
    labels = []

    # 假设文件夹包含四个子文件夹：class_0, class_1, class_2, class_3
    for class_index in range(num_classes):
        class_folder = os.path.join(img_folder, f"class_{class_index}")
        assert os.path.exists(class_folder), f"Folder: '{class_folder}' does not exist."

        # 遍历当前类别文件夹中的图片
        for img_name in os.listdir(class_folder):
            image_paths.append(os.path.join(class_folder, img_name))
            labels.append(class_index)  # 类别编号从 0 到 3

    # 数据集划分
    X_train, X_test, y_train, y_test = train_test_split(image_paths, labels, test_size=0.1, random_state=42)

    # 读取类别标签的 JSON 文件
    json_path = './class_indices.json'
    assert os.path.exists(json_path), f"File: '{json_path}' does not exist."
    with open(json_path, "r") as f:
        class_indict = json.load(f)

    # 创建并加载预训练模型
    model = create_model(num_classes=num_classes).to(device)
    model_weight_path = "./weights/best_model.pth"
    model.load_state_dict(torch.load(model_weight_path, map_location=device))
    model.eval()

    # 存储预测值和实际值
    y_pred = []
    y_true = []
    probabilities = []
    all_features = []  # 用于存储每张图像的特征
    # 进行预测
    with torch.no_grad():
        for img_path, label in zip(X_test, y_test):
            try:
                img = Image.open(img_path).convert("RGB")  # 确保图像为 RGB 格式
                img = data_transform(img)
                img = torch.unsqueeze(img, dim=0).to(device)  # 增加批次维度并移到设备上
                # 获取模型输出并提取特征
                features= model.forward_features(img)  # 提取头之前的特征

                # 保存提取的特征
                all_features.append(features.cpu().numpy())
                # 获取模型输出
                output = torch.squeeze(model(img)).cpu()
                predict = torch.softmax(output, dim=0)

                # 预测类别
                predicted_class = torch.argmax(predict).item()
                y_pred.append(predicted_class)
                y_true.append(label)
                probabilities.append(predict.numpy())
            except Exception as e:
                print(f"Error processing image {img_path}: {e}")

    # 计算准确率、召回率、F1分数
    accuracy = accuracy_score(y_true, y_pred)
    recall = recall_score(y_true, y_pred, average='macro')  # 使用宏平均
    f1 = f1_score(y_true, y_pred, average='macro')  # 使用宏平均

    print(f"Accuracy: {accuracy:.4f}")
    print(f"Recall (Macro Average): {recall:.4f}")
    print(f"F1 Score (Macro Average): {f1:.4f}")

    # 计算每个类别的指标
    print("Classification Report (Per Class):")
    print(classification_report(y_true, y_pred, target_names=[f'Class {i}' for i in range(num_classes)]))

    # 计算 ROC 曲线和 AUC
    y_true = np.array(y_true)
    probabilities = np.array(probabilities)  # 预测概率
    fpr = {}
    tpr = {}
    roc_auc = {}

    for i in range(num_classes):
        # 计算每个类别的 ROC 曲线
        fpr[i], tpr[i], _ = roc_curve(y_true == i, probabilities[:, i])
        roc_auc[i] = auc(fpr[i], tpr[i])

        # 绘制每个类别的 ROC 曲线
        plt.plot(fpr[i], tpr[i], label=f'Class {i} (AUC = {roc_auc[i]:.2f})')

    plt.plot([0, 1], [0, 1], color='gray', linestyle='--')  # 绘制随机分类的对角线
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('Receiver Operating Characteristic (ROC) Curve')
    plt.legend(loc='lower right')
    plt.show()


if __name__ == '__main__':
    main()
