# -*- coding: utf-8 -*-
"""汉化 alienrgb-gui.rc (UTF-16LE). 保留 & 助记符 / \n / 符号。"""
import re, sys

RC = "alienrgb-gui/alienrgb-gui.rc"

# 精确映射: en -> zh (保持 & 助记符, \n 原样)
M = {
    "AlienRGB Control": "AlienRGB 控制",
    "About AlienRGB Control": "关于 AlienRGB 控制",
    "Refresh": "刷新",
    "Exit": "退出",
    "E&xit": "退出(&X)",
    "&Update...": "更新(&U)...",
    "&Help": "帮助(&H)",
    "&About": "关于(&A)",
    "Save": "保存",
    "OK": "确定",
    "Active profile:": "当前配置:",
    "Mode:": "模式:",
    "Color:": "颜色:",
    "Fast": "快",
    "Slow": "慢",
    "Short": "短",
    "Long": "长",
    " Speed ": " 速度 ",
    " Length ": " 长度 ",
    "Actions:": "动作:",
    "Action settings:": "动作设置:",
    "From": "从",
    "To": "到",
    "Event source:": "事件源:",
    "Performance values:": "性能数值:",
    "Events:": "事件:",
    "Event type:": "事件类型:",
    "Trigger level:": "触发级别:",
    "Application settings": "应用程序设置",
    "Light Settings": "灯光设置",
    "Battery Mode Settings": "电池模式设置",
    "Fan and Power Settings": "风扇和电源设置",
    "sec.": "秒",
    "Screen refresh rate": "屏幕刷新率",
    "Version ": "版本 ",
    "Device:": "设备:",
    "Load settings": "加载设置",
    "Save settings": "保存设置",
    "Detect devices": "检测设备",
    "Remove light": "移除灯光",
    "Selected light:": "选中灯光:",
    "Highlight color": "高亮颜色",
    "Balance and brightness": "平衡与亮度",
    "Key": "按键",
    "Clear device": "清除设备",
    "Lights:": "灯光:",
    "Key code:": "键码:",
    "Profiles:": "配置:",
    "Applications:": "应用程序:",
    "Reset": "重置",
    "Copy active": "复制当前",
    "Triggers:": "触发器:",
    "Power": "电源",
    "Device effects...": "设备灯效...",
    "Operations:": "操作:",
    "Settings:": "设置:",
    "Set": "设置",
    "Refresh rate": "刷新率",
    "Add Lock": "添加锁定",
    "Fans": "风扇",
    "Power mode:": "电源模式:",
    "Temperature sensors": "温度传感器",
    "CPU mode AC:": "CPU 模式(交流电):",
    "Battery:": "电池:",
    "Clear Max.": "清除最大值",
    "Default boost": "默认加速",
    "Diming:": "调暗:",
    "Screen zones:": "屏幕区域:",
    "Input:": "输入:",
    "Calculation:": "计算:",
    "Low-level": "低级别",
    "Hi-level": "高级别",
    "Frequency/level:": "频率/级别:",
    "Colors": "颜色",
    "Reactions:": "反应:",
    "Audio source:": "音频源:",
    "Detected devices:": "检测到的设备:",
    "Apply selected": "应用所选",
    "Not listed": "未列出",
    "Please only select exactly the same devices!": "请仅选择完全相同的设备!",
    "Zones:": "区域:",
    "Gauge:": "仪表:",
    "Select from list": "从列表选择",
    "Add zone": "添加区域",
    "Balance & Brightness": "平衡与亮度",
    "Trigger:": "触发:",
    "Type:": "类型:",
    "Speed:": "速度:",
    "Width/Length:": "宽度/长度:",
    "Color list:": "颜色列表:",
    "Global speed:": "全局速度:",
    "Press a key": "按下按键",
    "Device effect": "设备灯效",
    "Tempo:": "节奏:",
    "Hardware effect": "硬件灯效",
    "Keypress effect": "按键灯效",
    "Select lights from list": "从列表选择灯光",
    "Restore": "恢复",
    "Lights On": "开启灯光",
    "Dim Lights": "调暗灯光",
    "Enable effects": "启用灯效",
    "Profile auto switch": "配置自动切换",
    # 多行串(按片段)
    "Check\\n Max. boost": "检测\\n 最大加速",
    "CPU\\nRAM\\nHDD\\nGPU\\nTemp\\nBattery\\nPower\\nFans\\nNetwork":
        "CPU\\n内存\\n硬盘\\n显卡\\n温度\\n电池\\n电源\\n风扇\\n网络",
    "Press highligted keyboard key to assign it's name.\\nDO NOT press ":
        "按下高亮的键盘按键以指定名称。\\n请勿按 ",
    " to cancel this window, use ": " 取消本窗口, 请使用 ",
    " button instead!": " 按钮代替!",
}

raw = open(RC, "rb").read()
assert raw[:2] == b"\xff\xfe", "rc 不是 UTF-16LE"
text = raw.decode("utf-16")
lines = text.split("\r\n") if "\r\n" in text else text.split("\n")
nl = "\r\n" if "\r\n" in text else "\n"

ctrl = re.compile(r"^(CAPTION|LTEXT|CTEXT|RTEXT|PUSHBUTTON|DEFPUSHBUTTON|CHECKBOX|RADIOBUTTON|GROUPBOX|MENUITEM|POPUP)\b")
changed = 0
untranslated = set()

def repl_q(m):
    global changed
    en = m.group(1)
    if en in M:
        changed += 1
        return '"' + M[en] + '"'
    # 带 & 助记符的整体未命中, 保留原文
    if re.search(r"[A-Za-z]{3}", en):
        untranslated.add(en)
    return m.group(0)

out = []
for line in lines:
    s = line.strip()
    if ctrl.match(s):
        out.append(re.sub(r'"((?:[^"\\]|\\.)*)"', repl_q, line))
    else:
        out.append(line)

new = nl.join(out)
open(RC, "wb").write(new.encode("utf-16"))

print(f"翻译 {changed} 处")
if untranslated:
    print("未翻译(需补充):")
    for u in sorted(untranslated):
        print("   ", repr(u))
