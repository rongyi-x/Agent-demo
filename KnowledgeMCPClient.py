#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""
@Project ：Agent
@File ：KnowledgeMCPClient.py
@Author ：RongYi
@Date ：2025/9/24 20:49
@E-mail ：2071914258@qq.com
"""
import os
from EmbeddingRetriever import EmbeddingRetriever
from sysprint import sysdisplay
from typing import NamedTuple

class ToolInfo(NamedTuple):
    """
    创建一个工具对象, 方便直接用.name .description访问
    """
    name: str
    description: str
    inputSchema: dict


class KnowledgeMCPClient:
    def __init__(self, model: str, emb_key: str, knowledge_dir: str):
        self.name = "knowledge"
        self.model = model
        self.emb_key = emb_key
        self.knowledge_dir = knowledge_dir
        self.retriever = None

    async def init(self):
        sysdisplay("知识库加载中")
        self.retriever = EmbeddingRetriever(self.model, self.emb_key)
        for file in os.listdir(self.knowledge_dir):
            path = os.path.join(self.knowledge_dir, file)
            with open(path, encoding="utf-8") as f:
                text = f.read()
                # 长文本切块 嵌入模型对输入有限制
                for chunk in self.chunk_text(text):
                    await self.retriever.embedDocument(chunk)
        sysdisplay("知识库加载完成")

    @staticmethod
    def chunk_text(text: str, chunk_size: int = 450, overlap: int = 50):
        """
        长文本切块函数
        :param text: 整个文本
        :param chunk_size: 每段文本长度
        :param overlap: 文本重复字段
        :return:
        """
        # i 为切割位置的下标
        chunks, i = [], 0
        while i < len(text):
            # 理想切割位置
            j = i + chunk_size
            if j >= len(text):
                # 剩下的文本小于 chunk_size 直接拿走退出
                chunks.append(text[i:])
                break

            # 从后往前找句号 保持句意完整
            nj = text.rfind('。', i, j)
            if nj == -1:
                # 找不到换行找
                nj = text.rfind('\n', i, j)
            if nj == -1:
                # 还是找不到 直接切
                nj = j

            chunks.append(text[i: nj + 1])
            # 起点回退
            i = nj + 1 - overlap

        return chunks

    def get_tools(self):
        # Agent 工具 MCP 格式 返回一个ToolInfo对象
        return [ToolInfo(
            name="search_knowledge",
            description="从本地知识库中检索与问题最相关的段落",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "用户问题或关键词"},
                },
                "required": ["query"]
            }
        )]

    async def call_tool(self, name: str, params: dict):
        if name != "search_knowledge":
            raise ValueError(f"未知的工具: {name}")
        query = params["query"]
        results = await self.retriever.retrieve(query, 3)
        # 返回文本
        return "\n\n".join(results)

    # async with 调用必要 兼容 MCPClient 的异步上下文管理器 (
    async def __aenter__(self):
        await self.init()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass