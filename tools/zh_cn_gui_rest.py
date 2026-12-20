# -*- coding: utf-8 -*-
"""汉化剩余两个 GUI: alien-mon.rc (UTF-16LE), alienfan-gui.cpp / alien-mon.cpp (GBK)。
保留 & 助记符 / \n / 硬件缩写 / 格式串 / URL / 类名。"""
import re

# ---------- 1) alien-mon.rc (UTF-16LE) ----------
RC = "alien-mon/alien-mon.rc"
M_RC = {
    "E&xit": "退出(&X)",
    "Exit": "退出",
    "&About": "关于(&A)",
    "Restore": "恢复",
    "Pause": "暂停",
    "Reset Min/Max": "重置最小/最大值",
    "About Alien Monitor": "关于 Alien 监控器",
    "Version ": "版本 ",
    "Copyright (c) T-Troll 2020-2026": "版权所有 (c) T-Troll 2020-2026",
    "OK": "确定",
    "Alien Monitor": "Alien 监控器",
    "Sensors": "传感器",
    "Settings": "设置",
    "Start with Windows": "随 Windows 启动",
    "Start minimized": "最小化启动",
    "Use Intel sensors": "使用 Intel 传感器",
    "Use Alienware sensors": "使用 Alienware 传感器",
    "Check for update": "检查更新",
    "Use Windows sensors": "使用 Windows 传感器",
    "Refresh every": "刷新间隔",
    "ms": "毫秒",
    "Show in tray": "显示在托盘",
    "Reset min/max": "重置最小/最大值",
    "Minimize": "最小化",
    "Selected sensor settings": "所选传感器设置",
    "Inverted": "反转",
    "Show Hidden": "显示隐藏项",
    "Hide": "隐藏",
    "Alarm": "警报",
    "Reset": "重置",
    "Then lower": "低于时",
    "Highlight at": "高亮于",
}

raw = open(RC, "rb").read()
assert raw[:2] == b"\xff\xfe", "rc 不是 UTF-16LE"
text = raw.decode("utf-16")
nl = "\r\n" if "\r\n" in text else "\n"
lines = text.split(nl)

# 所有含引号的控件行都处理 (包括 CONTROL)
ctrl = re.compile(r"^(CAPTION|LTEXT|CTEXT|RTEXT|PUSHBUTTON|DEFPUSHBUTTON|CHECKBOX|RADIOBUTTON|GROUPBOX|AUTORADIOBUTTON|MENUITEM|POPUP|CONTROL|EDITTEXT|AUTOCHECKBOX)\b")
changed = 0
untranslated = set()

def repl_q(m):
    global changed
    en = m.group(1)
    if en in M_RC:
        changed += 1
        return '"' + M_RC[en] + '"'
    if re.search(r"[A-Za-z]{3}", en) and not en.startswith("http") and "HREF" not in en:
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
print("alien-mon.rc translated:", changed)
if untranslated:
    print("  untranslated:")
    for u in sorted(untranslated):
        print("    ", repr(u))

# ---------- 2) cpp 字符串 (GBK) ----------
def patch_cpp(path, mapping):
    raw = open(path, "rb").read()
    text = raw.decode("gbk", errors="replace")
    cnt = 0
    for en, zh in mapping.items():
        needle = '"' + en + '"'
        repl = '"' + zh + '"'
        n = text.count(needle)
        if n:
            text = text.replace(needle, repl)
            cnt += n
    open(path, "wb").write(text.encode("gbk"))
    print(path, "translated:", cnt)

M_FAN_CPP = {
    "Efficient aggressive": "高效激进",
    "Compatible hardware not found!": "未找到兼容硬件!",
    "Fan curve": "风扇曲线",
    "Configuration saved!": "配置已保存!",
    "Configuration saved successfully.": "配置保存成功。",
    "Do you want to clear all curves for this fan?": "是否清除此风扇的所有曲线?",
    "Power mode - ": "电源模式 - ",
    "Power: ": "电源: ",
    "Fans UI update...\\n": "风扇界面更新...\\n",
    "Stop check": "停止检测",
    "Check\\n Max. boost": "检测\\n 最大加速",
    "Off": "关闭",
    "Enabled": "已启用",
    "Aggressive": "激进",
    "Efficient": "高效",
    "Error": "错误",
}
patch_cpp("alienfan-tools/alienfan-gui/alienfan-gui.cpp", M_FAN_CPP)

M_MON_CPP = {
    "%s\\nMin: %d\\nCur: %d\\nMax: %d": "%s\\n最小: %d\\n当前: %d\\n最大: %d",
}
patch_cpp("alien-mon/alien-mon.cpp", M_MON_CPP)
