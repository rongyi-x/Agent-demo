#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""
@Project ：Agent
@File ：main.py
@Author ：RongYi
@Date ：2025/9/23 17:11
@E-mail ：2071914258@qq.com
"""
import asyncio
import os
from MCPClient import MCPClient
from sysprint import sysdisplay
from Agent import Agent
from KnowledgeMCPClient import KnowledgeMCPClient


async def main():
    sysdisplay("Agent 初始化")

    # MCP 工具
    async with (
        # 网页抓取
        MCPClient("fetch", command="uvx", args=['mcp-server-fetch']) as fetch_client,
        # 文件读写
        MCPClient("file", command="npx", args=['-y', '@modelcontextprotocol/server-filesystem', current_dir]) as file_client,
        # 知识库
        KnowledgeMCPClient(emb_model, emb_key=emb_key, knowledge_dir=knowledge_dir) as knowledge_client,
    ):
        # 传入工具
        agent = Agent(model, API, baseurl, mcpClients=[fetch_client, file_client, knowledge_client])
        await agent.init()

        # 对话
        sysdisplay("多轮对话开始，输入 q 退出。")
        while True:
            user = input("\n👤 > ")
            if user.strip() in {"q", "quit"}:
                break
            assistant = await agent.invoke(user)
            print("🤖 >", assistant)


if __name__ == '__main__':
    # kimi
    model = "kimi-k2-0905-preview"
    API = "YOUR_API_KEY"
    baseurl = "https://api.moonshot.cn/v1"

    # embedding model
    emb_model = "BAAI/bge-large-zh-v1.5"
    emb_key = "YOUR_API_KEY"

    # Agent 权限目录
    current_dir = os.getcwd()

    # 知识库路径
    knowledge_dir = os.path.join(os.getcwd(), "knowledge")

    # 运行
    asyncio.run(main())

