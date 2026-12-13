# bburmabbur v1.0.6

## 修复
1. 进度/ZIP 重开后笔画丢失：禁止空画布覆盖非空样本；归一化坐标存盘
2. 非全屏绘画位移：笔画相对田字格 0~1 存储，缩放窗口不变形
3. ZIP 内含 progress_v106.json，可直接导入续画
4. 「手写彝文」置顶浮窗，可在其他软件光标处输出候选彝文
5. 虚影与笔画共用田字格几何，layout 写入进度
6. PyInstaller 内置 Python / fontTools / 全部依赖

```powershell
pip install -r requirements.txt
python main.py
python build_exe.py
```

## 古彝文字体（fonts/）

1. 把 `engenu.zip.00`、`engenu.zip.01`、`engenu.zip.02` 放进仓库的 **`fonts/`** 目录后 push。
2. GitHub Actions 构建前会运行 `scripts/prepare_fonts.py` 自动合并分卷并解压 `.ttf/.otf`。
3. 也可本地执行：`python scripts/prepare_fonts.py` 再 `python build_exe.py`。
