import pandas as pd
import torch
import torch.nn as nn
from generate_bytecode.demo_main import demo_main
from generate_bytecode.preprocessing import extractPureBytecode,get_opcode,simplify_opcode,get_csv,get_label_csv
from data_processing.get_Embedding import get_embedding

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

def predict(model, test_data):
    model.eval()  # 将模型设置为评估模式
    predictions = []
    with torch.no_grad():
        for inputs in test_data:
            outputs = model(inputs)
            predicted_labels = (outputs > 0.5).squeeze().int()
            predictions.append(predicted_labels.item())
    return predictions


def readfile(name):
    normal_data = pd.read_csv("dataset/embedding/smart_contract/normal.csv")

    vul_data = pd.read_csv("contract/csv/" + name + ".csv")
    X_test = pd.concat([normal_data[-vul_data.shape[0]:], vul_data[vul_data.shape[0] // 2:]], axis=0)


    return X_test




def ESCORT(filename, vul):
    # 读取数据
    X_test = readfile(filename)
    # print(X_train.shape, X_test.shape, y_train.shape, y_test.shape)
    X_test = torch.Tensor(X_test.values).long()

    model = torch.load('model_detect/model_'+vul+'.pth')
    predictions2 = predict(model, X_test)
    print(predictions2)
    return predictions2

# 生成字节码和操作码，并将操作码转换成向量
def processing(file_path,file_name):
    #生成字节码
    #bytecode_path=demo_main(file_path)
    #print("生成字节码")
    #转换成操作码
    #extractPureBytecode(bytecode_path,file_name)
    #print("转换成操作码")
    simplify_opcode(file_name)
    #print("简化操作码")
    get_csv(file_name)
    #print("得到csv文件")

    #转换成向量
    get_embedding(file_name)
    print("转换成向量")
    #投入模型中进行判断
    # dir=["reentrancy", "timestamp", "delegatecall","SBunchecked_low_level_calls"]
    # result=[]
    # for leak in dir:
         pred_result=ESCORT(leak)
    #     result.append(pred_result)
    #
    #
    # return result


def main():
    file_path="./contract/raw_contract/reentrancy_test.sol"
    file_name="reentrancy_test"
    processing(file_path, file_name)
    # result=processing(file_path,file_name)
    # print(result)

if __name__ == '__main__':
    main()