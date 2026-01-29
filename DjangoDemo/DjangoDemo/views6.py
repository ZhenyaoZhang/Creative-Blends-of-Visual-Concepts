import torch
from transformers import pipeline
from django.http import HttpResponse,HttpResponseRedirect,JsonResponse
import json
import numpy as np
from sklearn.preprocessing import QuantileTransformer


def QuantileTransformer_data(data_input):
    data = data_input

    # 转换为所需形式
    # data = [[item] for sublist in data1 for item in sublist]
    #data = [[0.167], [0.125], [0.062]...]

    transformer = QuantileTransformer(output_distribution='uniform')

    # 拟合并转换数据
    transformed_data = transformer.fit_transform(data)

    # normalized_data = [[round(item, 3) for item in sublist] for sublist in transformed_data]
    # 将每五个元素的列表扁平化，并重新分组
    normalized_data = [[round(transformed_data[i][0], 3) for i in range(j, j + 5)] for j in
                       range(0, len(transformed_data), 5)]

    print("原始数据:")
    print(data)
    print("变换后的数据:")
    print(normalized_data)
    return normalized_data




# 对两组实体进行情感分析，获得情感分数
def get_sentiment_score(sentiment_analysis,text):
    result = sentiment_analysis(text)[0]
    if result['label'] == 'POSITIVE':
        return result['score']
    elif result['label'] == 'NEGATIVE':
        return 1 - result['score']
    else:  # 处理中性情绪
        return 0.5  # 可以根据需要调整中性情绪的分数

def transfor(request):
    # 创建情感分析pipeline
    sentiment_analysis = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

    attributes_A = json.loads(request.GET.get('EntityArrayA'))
    attributes_B = json.loads(request.GET.get('EntityArrayB'))
    print("attributes_A:",attributes_A)
    print("attributes_B:",attributes_B)

    scores_A = [get_sentiment_score(sentiment_analysis,attribute) for attribute in attributes_A]
    scores_B = [get_sentiment_score(sentiment_analysis,attribute) for attribute in attributes_B]

    # 初始化一个空列表来存储平均分数的二维列表
    average_scores_results = []

    # 计算每对实体之间的情感分数平均值，并以二维列表形式存储结果
    for i in range(len(attributes_A)):
        # 初始化当前行的列表
        current_row = []
        for j in range(len(attributes_B)):
            # 计算当前对的平均分数并添加到当前行
            average_score = (scores_A[i] + scores_B[j]) / 2
            current_row.append(average_score)
        # 将当前行添加到结果列表中
        average_scores_results.append(current_row)

    # average_scores_results现在是一个二维列表，包含所有平均分


    # 原始数据
    data = average_scores_results

    # 将原始数据转换为一维数组以便找到最大最小值
    flat_data = [item for sublist in data for item in sublist]

    # 找到最大值和最小值
    min_val = min(flat_data)
    max_val = max(flat_data)

    # 进行归一化处理
    # normalized_data = [[round((item - min_val) / (max_val - min_val), 3) for item in sublist] for sublist in data]

    # y=log(x+1)
    # normalized_data = [[round(np.log1p(item), 3) for item in sublist] for sublist in data]

    #QuantileTransformer_data
    normalized_data = [[item] for sublist in data for item in sublist]
    normalized_data=QuantileTransformer_data(normalized_data)

    print("原始情感分数：")
    print(data)
    print("情感分数：")
    print(normalized_data)

    data1 = scores_A
    data2 = scores_B

    # 找到两个列表中的最小值
    min_value1 = min(min(data1), min(data2))

    # 找到两个列表中的最大值
    max_value1 = max(max(data1), max(data2))

    # # 进行归一化处理
    # normalized_data1 = [round((item - min_value1) / (max_value1 - min_value1), 3) for item in data1]
    #
    #
    # # 进行归一化处理
    # normalized_data2 = [round((item - min_value1) / (max_value1 - min_value1), 3) for item in data2]

     # y=log(x+1)
    # normalized_data1 = [round(np.log1p(item), 3) for item in data1]
    # normalized_data2 = [round(np.log1p(item), 3) for item in data2]
    # QuantileTransformer_data
    data1_2 = [[x] for x in data1] + [[x] for x in data2]

    data1_2_result = QuantileTransformer_data(data1_2)

    normalized_data1 = data1_2_result[0]
    normalized_data2 = data1_2_result[1]


    print(normalized_data1)
    print(normalized_data2)

    return JsonResponse({"result": normalized_data, "result_data1": normalized_data1, "result_data2": normalized_data2})





    # return JsonResponse({"result": normalized_data})





