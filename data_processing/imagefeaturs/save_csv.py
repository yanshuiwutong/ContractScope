import os
import json
import torch
import numpy as np
import csv
from PIL import Image
from torchvision import transforms
from model import convnext_tiny as create_model


def save_features_to_category_csv(features_list, image_paths, labels, category, output_folder):
    """将每个类别的特征保存到对应的 CSV 文件"""
    output_file = os.path.join(output_folder, f'class_{category}_features.csv')

    # 如果文件不存在，则写入表头
    file_exists = os.path.exists(output_file)

    with open(output_file, mode='a', newline='') as f:
        writer = csv.writer(f)

        # 如果是新文件，写入表头
        if not file_exists:
            header = ["image_name"] + [f"feature_{i}" for i in range(features_list[0].shape[0])] + ["label"]
            writer.writerow(header)

        # 写入每张图像的特征
        for i, feature in enumerate(features_list):
            if labels[i] == category:
                row = [image_paths[i]] + feature.tolist() + [labels[i]]
                writer.writerow(row)

    print(f"Features for class {category} saved to {output_file}")


def main():
    # 设置设备（GPU 或 CPU）
    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
    print(f"Using {device} device.")

    # 定义多分类相关参数
    num_classes = 4 # 4个类别
    img_size = 224

    data_transform = transforms.Compose([
        transforms.Resize(int(img_size * 1.14)),
        transforms.CenterCrop(img_size),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])

    # 读取图片文件夹
    img_folder = "./data/新建文件夹"  # 文件夹路径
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

    # 读取类别标签的 JSON 文件
    json_path = './class_indices.json'
    assert os.path.exists(json_path), f"File: '{json_path}' does not exist."
    with open(json_path, "r") as f:
        class_indict = json.load(f)

    # 创建并加载预训练模型
    model = create_model(num_classes=num_classes).to(device)
    model_weight_path = "./weights2/best_model.pth"
    model.load_state_dict(torch.load(model_weight_path, map_location=device))
    model.eval()

    # 存储图像的特征
    all_features = []  # 用于存储每张图像的特征
    all_image_paths = []  # 用于存储图像路径
    all_labels = []  # 用于存储图像的标签

    # 输出文件夹，用于保存各类别的 CSV 文件
    output_folder = "./output_features"
    os.makedirs(output_folder, exist_ok=True)

    # 提取每个图像的特征
    with torch.no_grad():
        for img_path, label in zip(image_paths, labels):
            try:
                img = Image.open(img_path).convert("RGB")  # 确保图像为 RGB 格式
                img = data_transform(img)
                img = torch.unsqueeze(img, dim=0).to(device)  # 增加批次维度并移到设备上

                # 获取模型输出并提取特征
                features= model.forward_features(img)  # 提取分类头之前的特征

                # 保存提取的特征
                all_features.append(features.cpu().numpy().flatten())  # 将特征展平为一维
                all_image_paths.append(img_path)  # 保存图像路径
                all_labels.append(label)

            except Exception as e:
                print(f"Error processing image {img_path}: {e}")

    # 将提取的特征按类别保存到对应的 CSV 文件
    for category in range(num_classes):
        save_features_to_category_csv(all_features, all_image_paths, all_labels, category, output_folder)


if __name__ == '__main__':
    main()
