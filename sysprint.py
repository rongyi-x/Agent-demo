#!/usr/bin/env python
# -*- coding: UTF-8 -*-
"""
@Project ：Agent
@File ：sysprint.py
@Author ：RongYi
@Date ：2025/9/23 12:59
@E-mail ：2071914258@qq.com
"""
from datetime import datetime
from colorama import Fore, Style


# 系统显示格式设置
def sysdisplay(info):
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"[{Fore.CYAN + current_time+ Style.RESET_ALL}] {info.center(50, '=')}")

