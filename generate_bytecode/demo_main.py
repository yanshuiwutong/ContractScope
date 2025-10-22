# -*- coding: utf-8 -*-
from generate_bytecode import demo1
from generate_bytecode import demo2
import os
import pandas as pd

def getDetectors(file_path):
    df = pd.read_csv(file_path,encoding = 'utf-8',dtype='string')
    return list(df['vul'])


def demo_main(file_path):
    # contracts_path = './dataset/contract5'
    demo1.pre_process(file_path)

    # 从指定路径的CSV文件中获取探测器列名，并赋值给cols变量
    # 这些列名可能用于后续的数据收集和分析
    cols = getDetectors('generate_bytecode//detectors.csv')
    # 在cols列表的开头插入'filename'列名，这表示后续的数据框将包含一个名为'filename'的列
    cols.insert(0,'filename')
    # 创建一个空的DataFrame，列名为cols中的元素
    # 此时，DataFrame没有数据，只有结构
    df = pd.DataFrame(columns=cols)
    # 创建一个字典，键为cols中的元素，值都初始化为字符串'0'
    # 这个字典将用于存储单个文件的分析结果
    dct = dict.fromkeys(cols, '0')
    if demo2.slither_execution(file_path, dct):
    # 如果函数执行成功（返回True），则将dct字典作为一行数据添加到df中
        df = df.append(dct, ignore_index=True)

    print("df:")
    print(df)
    # df.to_csv('./res.csv',encoding = 'utf-8')
        
            



