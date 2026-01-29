import torch
import numpy as np
from django.http import HttpResponse,HttpResponseRedirect,JsonResponse
import json
from transformers import DistilBertTokenizer, DistilBertModel
import torch
import clip

# # 加载DistilBERT模型和tokenizer
# tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased')
# model = DistilBertModel.from_pretrained('distilbert-base-uncased')
# device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
# model.to(device)
# def calculate_cosine_similarity(attributes_A, attributes_B):
#
#
#     # 初始化相似度矩阵
#     similarity_matrix = np.zeros((len(attributes_A), len(attributes_B)))
#
#     for i, attr_A in enumerate(attributes_A):
#         for j, attr_B in enumerate(attributes_B):
#             inputs_A = tokenizer(attr_A, return_tensors='pt', padding=True, truncation=True).to(device)
#             inputs_B = tokenizer(attr_B, return_tensors='pt', padding=True, truncation=True).to(device)
#
#             # 获取DistilBERT模型的隐藏状态
#             with torch.no_grad():
#                 outputs_A = model(**inputs_A)
#                 outputs_B = model(**inputs_B)
#
#             # 提取[CLS] token的隐藏状态
#             cls_embeddings_A = outputs_A.last_hidden_state[:, 0, :]
#             cls_embeddings_B = outputs_B.last_hidden_state[:, 0, :]
#
#             # 归一化隐藏状态
#             cls_embeddings_A = cls_embeddings_A / cls_embeddings_A.norm(dim=-1, keepdim=True)
#             cls_embeddings_B = cls_embeddings_B / cls_embeddings_B.norm(dim=-1, keepdim=True)
#
#             # 计算余弦相似度
#             similarity = (cls_embeddings_A @ cls_embeddings_B.t()).item()
#
#             # 将相似度保存到矩阵中
#             similarity_matrix[i, j] = similarity
#
#     return similarity_matrix
# #



device = "cuda" if torch.cuda.is_available() else "cpu"
# 使用 "openai/clip-vit-large-patch14" 代替 "ViT-B/32"
model, preprocess = clip.load("ViT-B/32", device=device)


def calculate_cosine_similarity(texts_a, texts_b):
    with torch.no_grad():
        text_features_a = model.encode_text(clip.tokenize(texts_a).to(device))
        text_features_b = model.encode_text(clip.tokenize(texts_b).to(device))


        # 计算点积
    dot_product = torch.matmul(text_features_a, text_features_b.T)

    # 计算范数
    norm_a = torch.norm(text_features_a, dim=1).unsqueeze(1)
    norm_b = torch.norm(text_features_b, dim=1).unsqueeze(0)

    # 计算余弦相似度
    cosine_similarity = dot_product / (norm_a * norm_b)

    return cosine_similarity




def Clip_Similarity(request):
    # 定义属性
    attributes_A = request.GET.get('EntityArrayA')
    attributes_B = request.GET.get('EntityArrayB')
    attributes_A=json.loads(attributes_A)
    attributes_B = json.loads(attributes_B)
    print(attributes_A)
    print(attributes_B)

    # 计算余弦相似度并打印结果
    similarity_matrix = calculate_cosine_similarity(attributes_A, attributes_B).tolist()

    # 处理数据，保留小数点后三位
    processed_data = [[round(num, 3) for num in sublist] for sublist in similarity_matrix]

    # 原始数据
    data = processed_data

    # 将原始数据转换为一维数组以便找到最大最小值
    flat_data = [item for sublist in data for item in sublist]

    # 找到最大值和最小值
    min_val = min(flat_data)
    max_val = max(flat_data)

    # 进行归一化处理
    normalized_data = [[round((item - min_val) / (max_val - min_val), 3) for item in sublist] for sublist in data]

    print("原始相似度：")
    print(data)
    print("相似度：")
    print(normalized_data)

    return JsonResponse(
        {"similarity_matrix": normalized_data,"base_data":data})

