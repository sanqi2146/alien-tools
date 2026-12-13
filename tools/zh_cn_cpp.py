# -*- coding: utf-8 -*-
"""汉化 cpp 中用户可见的硬编码字符串(下拉项/通知/状态)。
规则: 排除 ConfigHandler.cpp (内部配置键/值), 排除 SysMonHelper 的性能计数器名;
其余文件只替换精确界面串。
"""
import glob, os

os.chdir("alienrgb-gui")  # 从仓库根目录运行时进入源码目录

# 内部标识/配置键/系统计数器名 —— 绝不能翻, 翻了功能失效
EXCLUDE_FILES = {"ConfigHandler.cpp", "SysMonHelper.cpp", "CaptureHelper.cpp", "DXGIManager.cpp"}

# 用户可见字符串 -> 中文
M = {
    "Error": "错误", "Warning": "警告",
    "Can't delete last or default profile!": "无法删除最后一个或默认配置!",
    "Fan control not available.": "风扇控制不可用。",
    "Configuration saved successfully.": "配置保存成功。",
    "Reassigning power button, please wait...": "正在重新分配电源按键, 请稍候...",
    "You may need to reset light system hardware!": "你可能需要重置灯光系统硬件!",
    "No lights defined": "未定义灯光", "Out of memory": "内存不足",
    # 灯效名(下拉框)
    "Off": "关闭", "Static": "静态", "Breathing": "呼吸",
    "Side Wave": "侧向波浪", "Dual Wave": "双向波浪", "Pulse": "脉冲",
    "Morph": "渐变", "Bounce": "弹跳", "Laser": "激光", "Rainbow": "彩虹",
    "Wave": "波浪", "Rainbow wave": "彩虹波浪", "Circle wave": "环形波浪",
    "Random white (K)": "随机白 (K)", "One key (K)": "单键 (K)",
    "Circle out (K)": "扩散圆 (K)", "Wave out (K)": "扩散波 (K)",
    "Right wave (K)": "右向波 (K)", "Default": "默认", "Rain Drop (K)": "雨滴 (K)",
    "Running light": "跑马灯", "Gradient": "渐变", "Fill": "填充",
    "Star field": "星空", "Fade": "淡入淡出", "Breath": "呼吸",
    "Single-color": "单色", "Multi-color": "多色", "Back Morph": "背景渐变",
    "Horizontal": "水平", "Vertical": "垂直",
    "Diagonal (left)": "对角(左)", "Diagonal (right)": "对角(右)", "Radial": "径向",
    "Spectrum": "频谱",
    # 监控事件名(下拉框)
    "CPU load": "CPU 负载", "RAM load": "内存负载", "Storage load": "存储负载",
    "GPU load": "GPU 负载", "Network": "网络", "Temperature": "温度",
    "Battery level": "电池电量", "Fans RPM": "风扇转速", "Power usage": "电源使用",
    "Power mode": "电源模式", "Storage activity": "存储活动",
    "Network activity": "网络活动", "System overheat": "系统过热",
    "Low battery": "电池电量低", "Selected language": "语言变更",
    # 电源模式
    "Enabled": "启用", "Aggressive": "激进", "Efficient": "高效",
    "Efficient aggressive": "高效激进",
    # 其他界面串
    "Check\n Max. boost": "检测\n 最大加速", "Stop check": "停止检测",
    "Color": "颜色", "Color or Morph": "颜色或渐变", "Colors": "颜色",
    "Devices and Grids": "设备和网格", "Grid Effect": "网格灯效",
    "Keyboard": "键盘", "Ambient": "环境光", "Haptics": "触感",
    "Performance": "性能", "Monitoring": "监控", "Zones": "区域",
    "Lights": "灯光", "Profiles": "配置", "Settings": "设置",
    "Fans and Power": "风扇和电源", "Events Monitoring": "事件监控",
    "New Profile": "新建配置", "BIOS Power mode": "BIOS 电源模式",
    "Power source": "电源", "Event": "事件", "Main": "主",
    "Indicator": "指示灯",
}

changed = {}
for f in glob.glob("*.cpp"):
    if f in EXCLUDE_FILES:
        continue
    text = open(f, encoding="utf-8", errors="replace").read()
    orig = text
    n = 0
    for en, zh in M.items():
        needle = '"' + en + '"'
        if needle in text:
            c = text.count(needle)
            text = text.replace(needle, '"' + zh + '"')
            n += c
    if text != orig:
        # 项目 CharacterSet=NotSet(MBCS), 中文源码须存 GBK, 否则 MSVC 按系统代码页解读会乱码
        data = text.replace("\r\n", "\n").replace("\n", "\r\n").encode("gbk")
        open(f, "wb").write(data)
        changed[f] = n

print("cpp 翻译统计:")
for f, n in sorted(changed.items()):
    print(f"  {f}: {n} 处")
print(f"总计 {sum(changed.values())} 处, {len(changed)} 个文件")
