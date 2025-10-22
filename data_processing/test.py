import pickle
from keras.preprocessing.text import Tokenizer

# 打开 pickle 文件
pickle_file = "tok_before.pickle"
try:
    with open(pickle_file, 'rb') as file:
        # 从 pickle 文件中加载对象
        loaded_tokenizer = pickle.load(file)

        # 打印加载的对象的类型
        print("Loaded object type:", type(loaded_tokenizer))

        # 使用 dir() 函数列出对象的属性和方法
        print("Attributes and methods of loaded tokenizer object:")
        print(dir(loaded_tokenizer))

        # 这里示例访问对象的某些属性或方法
        # 例如，你可以尝试打印词汇表
        print("Vocabulary of the loaded tokenizer:")
        print(loaded_tokenizer.word_index)
except FileNotFoundError:
    print(f"文件 '{pickle_file}' 未找到。")
except pickle.UnpicklingError:
    print(f"无法解析文件 '{pickle_file}' 中的数据。")
except IOError:
    print(f"无法读取文件 '{pickle_file}'。")
