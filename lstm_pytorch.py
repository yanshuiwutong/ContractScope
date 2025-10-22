import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.model_selection import train_test_split
from tools import getdataset2


class MyModel(nn.Module):
    def __init__(self, input_size):
        super(MyModel, self).__init__()

        self.embedding = nn.Embedding(input_size, 20)
        self.gru = nn.GRU(20, 64, batch_first=True)
        self.fc1 = nn.Linear(64, 64)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(64, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        embedded = self.embedding(x)
        gru_output, _ = self.gru(embedded)
        gru_output = gru_output.unsqueeze(0)  # 添加一个维度
        gru_output = gru_output[:, -1, :]  # 取最后一个时间步的输出
        fc1_output = self.relu(self.fc1(gru_output))
        fc2_output = self.sigmoid(self.fc2(fc1_output))
        return fc2_output


def train_model(model, train_data, train_labels, criterion, optimizer, num_epochs):
    model.train()  # 将模型设置为训练模式
    #train_data = torch.Tensor(train_data.values).long()
    for epoch in range(num_epochs):
        running_loss = 0.0
        for inputs, labels in zip(train_data, train_labels):
            optimizer.zero_grad()

            outputs = model(inputs)
            loss = criterion(outputs.squeeze(), labels.float())
            loss.backward()
            optimizer.step()

            running_loss += loss.item()

        epoch_loss = running_loss / len(train_data)
        print(f"Epoch {epoch + 1}/{num_epochs}, Loss: {epoch_loss}")


def predict(model, test_data):
    model.eval()  # 将模型设置为评估模式
    predictions = []
    with torch.no_grad():
        for inputs in test_data:
            outputs = model(inputs)
            predicted_labels = (outputs > 0.5).squeeze().int()
            predictions.append(predicted_labels.item())
    return predictions


def ESCORT(vul):
    # 读取数据
    X_train, X_test, y_train, y_test = getdataset2(vul, generated_num=0)
    print(X_train.shape, X_test.shape, y_train.shape, y_test.shape)
    X_train = torch.Tensor(X_train.values).long()
    X_test = torch.Tensor(X_test.values).long()
    y_train = torch.Tensor(y_train).float()
    y_test = torch.Tensor(y_test).float()

    # 对数据集的标签数据进行one-hot编码
    # train_y = get_onehot(y_train)
    # test_y = get_onehot(y_test)

    model = MyModel(input_size=500)
    criterion = nn.BCELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

    # train_data = ...  # 准备好的训练数据
    # train_labels = ...  # 对应的标签数据

    num_epochs = 15  # 假设训练10个epoch
    train_model(model, X_train, y_train, criterion, optimizer, num_epochs)

    # test_data = ...  # 准备好的测试数据
    predictions = predict(model, X_test)

    from sklearn import metrics
    # print(test_pre.shape,y_test.shape)
    print(metrics.classification_report(y_test, predictions))

    # 保存整个模型
    torch.save(model, 'model_'+vul+'.pth')
    # 加载整个模型
    model = torch.load('model_'+vul+'.pth')
    predictions2 = predict(model, X_test)

    from sklearn import metrics
    # print(test_pre.shape,y_test.shape)
    print(metrics.classification_report(y_test, predictions2))


if __name__ == '__main__':
    file = ["SBunchecked_low_level_calls"]
    for name in file:
        f1 = ESCORT(name)