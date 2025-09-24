#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""
@Project ：Agent
@File ：Agent.py
@Author ：RongYi
@Date ：2025/9/23 16:32
@E-mail ：2071914258@qq.com
"""
import json
from chatBot import ChatBot
from sysprint import sysdisplay


class Agent:
    def __init__(self, model: str, api: str, base_url: str,  mcpClients: list = [], sysprompt: str = "", context: str = ""):
        self.model = model
        self.api = api
        self.base_url = base_url
        self.sysprompt = sysprompt
        self.context = context
        self.mcpClients = mcpClients  # 传入可以使用的工具列表

    async def init(self):
        """
        初始化 读取工具传入 ChatBot
        :return:
        """
        sysdisplay("初始化 LLM 和 TOOLS")
        all_tools = []
        for client in self.mcpClients:
            # 将 MCP 格式转换成 OpenAI 的 TOOLS格式
            all_tools.extend([self.convert_mcp_tool_to_openai(tool) for tool in client.get_tools()])
        sysdisplay("初始化完成")

        # 传入 LLM
        self.llm = ChatBot(self.model, self.api, self.base_url, all_tools, self.sysprompt, self.context)

    @staticmethod
    def convert_mcp_tool_to_openai(mcp_tool):
        return {
            "type": "function",
            "function": {
                "name": mcp_tool.name,
                "description": mcp_tool.description or "",
                "parameters": mcp_tool.inputSchema
        }
    }

    async def invoke(self, prompt: str):
        # 传入对话
        response = await self.llm.chat(prompt)

        while response["toolCalls"]:
            for tool_call in response["toolCalls"]:
                # 寻找 mcp 工具
                mcp = next(
                    (client for client in self.mcpClients if any(
                        tool.name == tool_call["function"]["name"] for tool in client.get_tools()
                    ))
                )

                sysdisplay("请求调用工具")
                sysdisplay(f"Calling tool: {tool_call['function']['name']}")
                sysdisplay(f"Arguments: {tool_call['function']['arguments']}")

                result = await mcp.call_tool(
                    tool_call['function']['name'],
                    json.loads(tool_call['function']['arguments'])  # json 格式读取
                )

                self.llm.appendToolResult(tool_call["id"], str(result))

            # 继续对话
            response = await self.llm.chat()  # 补充回答
        # 没有工具调用，结束对话
        return response['content']

