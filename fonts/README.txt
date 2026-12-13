fonts/ — 把古彝文字体或分卷包放在这里，再 push 到 GitHub
========================================================

分卷包（推荐文件名）：
  fonts/engenu.zip.00
  fonts/engenu.zip.01
  fonts/engenu.zip.02

GitHub Actions 构建前会自动运行：
  python scripts/prepare_fonts.py
合并分卷并解压出 .ttf / .otf，再打进 exe。

也可直接放两个字体文件到本目录。
