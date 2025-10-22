import numpy as np
import matplotlib.pyplot as plt
from tensorflow.python.keras.optimizer_v2.rmsprop import RMSProp

from tools import getdataset3


def LSTM_classfication(name, generated_num):
    max_len = 500
    max_words = 128

    # 读取数据
    X_train, X_test, y_train,  y_test = getdataset3(name, generated_num)
    print(X_train.shape, X_test.shape, y_train.shape, y_test.shape)

    ## 对数据集的标签数据进行编码
    from sklearn.preprocessing import LabelEncoder, OneHotEncoder
    le = LabelEncoder()
    train_y = le.fit_transform(y_train).reshape(-1, 1)
    test_y = le.transform(y_test).reshape(-1, 1)
    # 对数据集的标签数据进行one-hot编码
    ohe = OneHotEncoder()
    train_y = ohe.fit_transform(train_y).toarray()
    test_y = ohe.transform(test_y).toarray()
    print(train_y.shape, test_y.shape)

    """创建模型"""
    from keras.models import Model
    from keras.layers import LSTM, Dense, Dropout, Input, Embedding

    # 定义LSTM模型
    inputs = Input(name='inputs', shape=[max_len])
    # Embedding(词汇表大小,batch大小,每个新闻的词长)
    layer = Embedding(max_words + 1, 128, input_length=max_len)(inputs)
    layer = LSTM(64, name="LSTM")(layer)
    layer = Dense(64, activation="relu", name="FC")(layer)
    layer = Dropout(0.5)(layer)
    layer = Dense(2, activation="softmax", name="FC2")(layer)
    model = Model(inputs=inputs, outputs=layer)
    model.summary()

    #from keras.optimizers.optimizer.rmsprop import RMSProp
    # model.compile(loss="SparseCategoricalCrossentropy", optimizer=rmsprop_v2(), metrics=["accuracy"])
    model.compile(loss="categorical_crossentropy", optimizer=RMSProp(), metrics=["accuracy"])

    """模型的训练和预测"""
    # 模型训练
    model.fit(X_train, train_y, batch_size=128, epochs=20,
                          # validation_data=(val_seq_mat, val_y),
                          # callbacks=[EarlyStopping(monitor='val_loss', min_delta=0.0001)]  # 当val_loss不再提升时停止训练
                          )
    # loss = model_fit.history['loss']
    # val_loss = model_fit.history['val_loss']

    # 对测试集进行预测
    test_pre = model.predict(X_test)
    print(np.argmax(test_pre, axis=1))
    # 使用指标对效果进行验证
    # from sklearn import metrics
    # print(metrics.classification_report(np.argmax(test_y, axis=1), np.argmax(test_pre, axis=1)))
    # F1 = metrics.classification_report(np.argmax(test_y, axis=1), np.argmax(test_pre, axis=1), output_dict=True)['macro avg']['f1-score']
    # print(F1)
    num = 0
    for i in range(X_test.shape[0]):
        if np.argmax(test_pre, axis=1)[i]>0:
            num += 1
    return num

if __name__ == '__main__':
    name = "unknown"
    # f1 = LSTM_classfication(name, 0)
    X = [500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000] # 1500

    print("=================" + name + "==================")
    F1 = []
    for i in (500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000):
        generated_num = i
        f1 = LSTM_classfication(name, generated_num)
        F1.append(f1)
    plt.plot(X, F1)
    plt.show()
