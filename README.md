# ꏀꁱꂷꁱꌷ (shytbburmabbursso) 1.0.0

标准古彝文前版本书写软件的练习软件，各文字和各动植物和物品练习鼠标绘画的软件

## 软件模块
- Part A：共用绘画内核（田字格、参考虚影、铅笔、直线、矩形、椭圆、撤销/重做、JSON保存）。
- Part D：本地练习目录、参考图层、步骤提示和进度记录基础框架。


## 构建与运行

- 目标：Windows x64。
- 开发环境：Python 3.11+、PySide6。
- 本地开发：`pip install -r requirements.txt`，然后运行 `python src/main/python/main.py`。
- Windows 打包：运行 `build.bat`。
- GitHub：推送代码后，在 Actions 中运行 Windows 构建并下载 Artifact。
- 最终 EXE 使用 PyInstaller `--onefile --windowed`，Python 运行时及依赖随 EXE 打包。

注意：Part A 已提供可运行的基础画布实现；高级贝塞尔节点编辑、完整对象捕捉、极轴、自动平滑、字体轮廓修复和完整练习素材库属于后续迭代。Windows 7 与 Python 3.11/PySide6 的兼容性不能保证；本版本默认以 Windows 10/11 为主构建目标，Win7 需要单独的旧运行时适配构建。


## Windows 版本资源信息
- FileDescription: 标准古彝文前版本书写软件的练习软件，各文字和各动植物和物品练习鼠标绘画的软件
- FileVersion: 1.0.0
- ProductName: shytbburmabbursso
- ProductVersion: 1.0.0
- LegalCopyright: 泸沽实验三班
- Language: 简体中文
