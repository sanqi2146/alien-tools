# -*- coding: utf-8 -*-
"""汉化 alienfan-gui.rc (UTF-16LE)。保留 & 助记符 / \n / 硬件缩写。"""
import re

RC = "alienfan-tools/alienfan-gui/alienfan-gui.rc"

# 精确映射 en -> zh; 保留 & 助记符与 \n
M = {
    "E&xit": "退出(&X)",
    "Exit": "退出",
    "S&ave": "保存(&A)",
    "Save": "保存",
    "&Settings": "设置(&S)",
    "Start with &windows": "随 Windows 启动(&W)",
    "Start m&inimized": "最小化启动(&I)",
    "&Keyboard shortcuts": "键盘快捷键(&K)",
    "NumLock &Indicator": "NumLock 指示灯(&I)",
    "Check for &updates": "检查更新(&U)",
    "Disable &AWCC": "禁用 AWCC(&A)",
    "Restore &power mode": "恢复电源模式(&P)",
    "Forced control": "强制控制",
    "Enable OC": "启用超频",
    "Use Disk sensors": "使用磁盘传感器",
    "&About": "关于(&A)",
    "&Restore": "恢复(&R)",
    "Restore": "恢复",
    "&Power": "电源(&P)",
    "&G-Mode": "G 模式(&G)",
    "About Alien Fan Control": "关于 Alien 风扇控制",
    "Alienware Fan Control": "Alienware 风扇控制",
    "Copyright T-Troll (c) 2021-2025": "版权所有 T-Troll (c) 2021-2025",
    "OK": "确定",
    "&Minimize": "最小化(&M)",
    "Minimize": "最小化",
    "Fans:": "风扇:",
    "Power mode:": "电源模式:",
    "Temperature sensors:": "温度传感器:",
    "CPU mode AC:": "CPU 模式(交流供电):",
    "Battery:": "电池:",
    "Clear Max.": "清除最大值",
    "Check\\n Max. boost": "检测\\n 最大加速",
    "Default boost": "默认加速",
    "Polling:": "轮询:",
    # TCC / XMP / G-Mode / AWCC / OC 为硬件缩写, 不翻译
}

raw = open(RC, "rb").read()
assert raw[:2] == b"\xff\xfe", "rc 不是 UTF-16LE"
text = raw.decode("utf-16")
nl = "\r\n" if "\r\n" in text else "\n"
lines = text.split(nl)

ctrl = re.compile(r"^(CAPTION|LTEXT|CTEXT|RTEXT|PUSHBUTTON|DEFPUSHBUTTON|CHECKBOX|RADIOBUTTON|GROUPBOX|AUTORADIOBUTTON|MENUITEM|POPUP)\b")
changed = 0
untranslated = set()

def repl_q(m):
    global changed
    en = m.group(1)
    if en in M:
        changed += 1
        return '"' + M[en] + '"'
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

open(RC, "wb").write(nl.join(out).encode("utf-16"))
print("translated:", changed)
if untranslated:
    print("untranslated:")
    for u in sorted(untranslated):
        print("   ", repr(u))
