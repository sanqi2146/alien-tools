# Alien Tools 中文版 (zh-CN)

基于上游 [T-Troll/alien-tools](https://github.com/T-Troll/alien-tools) master 分支的简体中文界面分支。

## 汉化范围（仅图形界面工具）

本分支只汉化**有图形界面**的工具，命令行工具（alienfan-cli、alienrgb-cli）与库保持原样。

- **alienrgb-gui**（AlienRGB 控制）：界面全量中文
  - `alienrgb-gui.rc`（UTF-16LE）：113 处对话框/菜单/按钮/标签文本
  - 10 个 cpp 文件（GBK）：99 处硬编码字符串 —— 灯效名、监控事件名、电源模式、下拉框选项、通知提示、错误警告
- **alienfan-gui**（Alien 风扇控制，电源模式/风扇/TCC/XMP/G-Mode）：界面全量中文
  - `alienfan-gui.rc`（UTF-16LE）：33 处菜单/按钮/标签
  - `alienfan-gui.cpp`（GBK）：16 处提示/错误/状态字符串
- **alien-mon**（Alien 监控器）：界面全量中文
  - `alien-mon.rc`（UTF-16LE）：33 处菜单/按钮/复选框/标签
  - `alien-mon.cpp`（GBK）：1 处托盘提示格式串
- **不做**：alienfan-cli / alienrgb-cli（无界面）、各 SDK/库、LightFX（无实际界面文本）
- 保留全部 `&` 助记符（如 `退出(&X)`）、`\n` 换行、硬件缩写（TCC/XMP/AWCC/OC）、版权声明
- **不翻译**配置键名、注册表路径、格式符（%s/%d）、URL、日志、命令、文件名、WMI 性能计数器名、Windows 控件类名（Button/SysListView32）—— 保证功能逻辑零改动

## 编译要求

- Visual Studio 2019 / 2026（上游要求）
- **中文 Windows 环境**：项目 `CharacterSet=NotSet`（MBCS），cpp 中文源码以 **GBK** 保存，rc 以 **UTF-16LE** 保存。在中文系统代码页（936）下编译即得到正确中文界面
- 直接打开 `alien-tools.sln` 编译即可，无需额外步骤

## 汉化脚本（可重复执行）

改动集中在 `tools/` 下四个脚本，上游升级后按对应组件重跑即可：

```
python tools/zh_cn_rc.py          # alienrgb-gui.rc（UTF-16LE）
python tools/zh_cn_cpp.py         # alienrgb-gui 的 cpp（GBK）
python tools/zh_cn_alienfan_rc.py # alienfan-gui.rc（UTF-16LE）
python tools/zh_cn_gui_rest.py    # alien-mon.rc + alienfan-gui.cpp + alien-mon.cpp
```

脚本采用精确映射表 + 控件行白名单，保留 `&` 助记符与格式符，不会误伤功能字符串。路径基于仓库根目录，请在根目录执行。

## 说明

- 本分支仅做界面文本本地化，不涉及任何功能代码逻辑改动
- 上游新版本合并后，重新执行两个脚本并解决冲突即可更新中文版
- 原项目 MIT 许可，中文版遵循同样的许可与署名要求，作者署名 T-Troll 保留
