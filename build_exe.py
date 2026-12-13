import os
import PyInstaller.__main__

args = [
    "main.py",
    "--name=bburmabbur_v1.0.6",
    "--version-file=file_version_info.txt",
    "--onefile",
    "--windowed",
    "--clean",
    "--noconfirm",
]

ico_file = os.path.join("assets", "app_icon.ico")
png_file = os.path.join("assets", "app_icon.png")

if os.path.exists(ico_file):
    args.append(f"--icon={ico_file}")
if os.path.exists(png_file):
    args.append(f"--add-data={png_file}{os.pathsep}assets")
if os.path.isdir("fonts"):
    args.append(f"--add-data=fonts{os.pathsep}fonts")

# 强制把 fontTools 整包打进 exe，避免运行时 ImportError
args.extend([
    "--hidden-import=fontTools",
    "--hidden-import=fontTools.ttLib",
    "--hidden-import=fontTools.ttLib.tables",
    "--hidden-import=fontTools.pens",
    "--hidden-import=fontTools.pens.ttGlyphPen",
    "--hidden-import=fontTools.fontBuilder",
    "--hidden-import=fontTools.misc",
    "--hidden-import=fontTools.misc.transform",
    "--collect-all=fontTools",
    "--collect-submodules=fontTools",
    "--hidden-import=yi_ime_panel",
    "--hidden-import=ime_engine",
    "--hidden-import=sample_levels",
])

PyInstaller.__main__.run(args)
