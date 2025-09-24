#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""
@Project ：Agent
@File ：EmbeddingRetriever.py
@Author ：RongYi
@Date ：2025/9/24 19:43
@E-mail ：2071914258@qq.com
"""
import requests
from VectorStore import VectoreStore


class EmbeddingRetriever:
    def __init__(self, model: str, emb_key: str):
        self.embedding_model = model
        self.emb_key = emb_key
        self.vectorStore = VectoreStore()  # 向量存储

    async def request_embedding(self, text: str):
        """
        请求嵌入, 基于官方提供模板修改
        :param text: 嵌入文本
        :return: 文本向量
        """
        url = "https://api.siliconflow.cn/v1/embeddings"

        payload = {
            "model": self.embedding_model,
            "input": text
        }
        headers = {
            "Authorization": f"Bearer {self.emb_key}",
            "Content-Type": "application/json"
        }

        response = requests.post(url, json=payload, headers=headers)

        # 知识库嵌入的返回值
        print("HTTP status:", response.status_code)
        print("Raw body:", response.text)

        return response.json()["data"][0]["embedding"]  # 只返回向量

    # 接口函数
    async def embedDocument(self, text: str):
        """
        document 转向量 + 储存
        :param text:
        :return:
        """
        emb = await self.request_embedding(text)
        self.vectorStore.addEmbedding(emb, text)
        return emb

    async def retrieve(self, query: str, top_k: int):
        """
        查询 document 中最近的 top_k 个段落
        :param query:
        :param top_k:
        :return:
        """
        # query 转向量
        query_emb = await self.request_embedding(query)
        # 查询文本
        return self.vectorStore.search(query_emb, top_k)



