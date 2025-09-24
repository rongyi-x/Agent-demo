#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""
@Project ：Agent
@File ：VectorStore.py
@Author ：RongYi
@Date ：2025/9/24 19:44
@E-mail ：2071914258@qq.com
"""
import numpy as np


class VectoreStore:
    def __init__(self):
        self.embedding = []
        self.text = []

    def addEmbedding(self, embedding, text):
        self.embedding.append(np.asarray(embedding, dtype=np.float32))
        self.text.append(text)

    def search(self, query, top_k: int = 3):
        q = np.asarray(query, dtype=np.float32)
        # 余弦相似度定义: cos_sim(x,q)= x⋅q / ∥x∥∥q∥
        # 计算余弦相似度 emb:(N, d) * q:(d, ) / 模长 -> (N, ) 拿到 N 个余弦相似度
        scores = np.dot(self.embedding, q) / (
            np.linalg.norm(self.embedding, axis=1) * np.linalg.norm(q) + 1e-9
        )

        # arg partition: 只保证右边的 top_k 个为最大的数 -> id
        top_idx = np.argpartition(scores, -top_k)[-top_k:]

        # 按照分数降序排列 top_idx
        top_idx = top_idx[np.argsort(-scores[top_idx])]
        # 返回文本 相似度从高到低
        return [self.text[i] for i in top_idx]
