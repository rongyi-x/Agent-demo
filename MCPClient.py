#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""
@Project ：Agent
@File ：MCPClient.py
@Author ：RongYi
@Date ：2025/9/23 14:40
@E-mail ：2071914258@qq.com
MCP层 负责工具调用
"""
from mcp import StdioServerParameters, ClientSession  # 输入参数
from mcp.client.stdio import stdio_client  # 外部进程通讯


class MCPClient:
    def __init__(self, name, command, args):
        self.name = name
        self.command = command
        self.args = args
        self.session = None
        self.tools = []

    async def init(self):
        await self.connect_to_server()

    async def __aenter__(self):
        """
        连接到 MCP 服务器
        :return:
        """

        server_params = StdioServerParameters(command=self.command, args=self.args)

        # 连接 MCP 服务器 拿到工具列表
        # 注意 需要将 MCP 格式转化成 OpenAI的格式

        self._stdio_ctx = stdio_client(server_params)
        stdio, write = await self._stdio_ctx.__aenter__()
        self.session = ClientSession(stdio, write)
        await self.session.__aenter__()
        await self.session.initialize()
        self.tools = (await self.session.list_tools()).tools
        return self

    def get_tools(self):
        return self.tools

    async def call_tool(self, name: str, params: dict):
        return await self.session.call_tool(name=name, arguments=params)

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """
        关闭 MCP 连接
        :return:
        """
        # 逆序清理
        await self.session.__aexit__(exc_type, exc_val, exc_tb)
        await self._stdio_ctx.__aexit__(exc_type, exc_val, exc_tb)



