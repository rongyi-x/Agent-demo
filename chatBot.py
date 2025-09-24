#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""
@Project ：Agent
@File ：ChatBot.py
@Author ：RongYi
@Date ：2025/9/23 12:47
@E-mail ：2071914258@qq.com
大模型通讯模块
"""
from openai import OpenAI
from sysprint import sysdisplay


class ChatBot:
    def __init__(self, model: str, api_key: str, base_url: str, tools: list = None,
                 system_prompt: str = "", context: str = ""):
        self.model = model
        self.tools = tools
        self.message = []  # 存储用户信息
        if system_prompt:
            # 系统提示词
            self.message.append({"role": "system", "content": system_prompt})
        if context:
            # 上下文信息
            self.message.append({"role": "user", "content": context})

        self.client = OpenAI(api_key=api_key, base_url=base_url)

    # 异步函数
    async def chat(self, prompt=None):
        """
        模型对话函数
        :param prompt:
        :return:
        """
        sysdisplay("Chat")
        if prompt:
            self.message.append({"role": "user", "content": prompt})

        completion = self.client.chat.completions.create(
            model=self.model,
            messages=self.message,
            tools=self.tools,
            stream=True,  # 流式输出
            temperature=0.6,
        )

        # 非流式输出
        # print(completion.choices[0].message.content)

        # 流式输出拼接
        content = ""
        toolCalls = []
        for chunk in completion:
            delta = chunk.choices[0].delta
            if delta.content:
                # 文本拼接
                content += delta.content
            if delta.tool_calls:
                # 函数调用拼接
                toolCalls = self.accumulate_tool_calls(delta.tool_calls, toolCalls)

        # 将对话添加到上下文中 tool_calls 需要格式转换
        self.message.append({
            "role": "assistant",
            "content": content,
            "tool_calls":
                [{"id": call["id"], "type": "function", "function": call["function"]}
                 for call in toolCalls] if toolCalls else None
        })

        return {
            "content": content,
            "toolCalls": toolCalls
        }

    def accumulate_tool_calls(self, delta_tools: list, calls: list[dict]):
        """
        将流式输出的 delta.tool_calls 拼接成完整的 calls 列表
        :param delta_tools:
        :param calls:
        :return:
        """
        for delta in delta_tools:
            # 多个函数处理
            idx = delta.index
            while idx >= len(calls):
                calls.append({"id": "", "function": {"name": "", "arguments": ""}})

            # 拼接当前函数信息
            curr = calls[idx]
            if delta.id is not None:
                curr["id"] += delta.id
            if delta.function.name is not None:
                curr["function"]["name"] += delta.function.name
            if delta.function.arguments is not None:
                curr["function"]["arguments"] += delta.function.arguments

        return calls

    def appendToolResult(self, toolCallID: str, toolOutput: str):
        """
        添加工具函数返回的信息
        :param toolCallID:
        :param toolOutput:
        :return:
        """
        self.message.append({
            "role": "tool",
            "content": toolOutput,
            "tool_call_id": toolCallID
        })

