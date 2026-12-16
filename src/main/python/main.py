import sys, json
from pathlib import Path
from PySide6.QtWidgets import (QApplication,QMainWindow,QWidget,QHBoxLayout,QVBoxLayout,
    QTreeWidget,QTreeWidgetItem,QLabel,QPushButton,QTextEdit,QMessageBox,QProgressBar)
from PySide6.QtGui import QShortcut,QKeySequence
from canvas import DrawingCanvas

LIB=Path(__file__).resolve().parent.parent.parent.parent/"assets"/"library"

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle("ꏀꁱꂷꁱꌷ"); self.resize(1500,920)
        self.current=None; self.step_index=0
        root=QWidget();self.setCentralWidget(root);layout=QHBoxLayout(root)
        self.tree=QTreeWidget();self.tree.setHeaderLabel("练习目录")
        layout.addWidget(self.tree,1)
        center=QVBoxLayout();layout.addLayout(center,4)
        row=QHBoxLayout()
        for label,tool in [("铅笔","pencil"),("直线","line"),("矩形","rect"),("椭圆","ellipse")]:
            b=QPushButton(label);b.clicked.connect(lambda checked=False,t=tool:self.canvas.set_tool(t));row.addWidget(b)
        center.addLayout(row);self.canvas=DrawingCanvas();center.addWidget(self.canvas,1)
        buttons=QHBoxLayout()
        for label,fn in [("撤销",self.canvas.undo),("重做",self.canvas.redo),("清空",self.canvas.clear),("完成本步",self.next_step)]:
            b=QPushButton(label);b.clicked.connect(fn);buttons.addWidget(b)
        center.addLayout(buttons)
        right=QVBoxLayout();layout.addLayout(right,2)
        right.addWidget(QLabel("步骤提示"))
        self.title=QLabel("请选择练习");right.addWidget(self.title)
        self.steps=QTextEdit();self.steps.setReadOnly(True);right.addWidget(self.steps,1)
        self.hint=QLabel("下一笔建议：选择左侧练习后开始绘画。");self.hint.setWordWrap(True);right.addWidget(self.hint)
        self.progress=QProgressBar();right.addWidget(self.progress)
        self.tree.itemClicked.connect(self.load_exercise)
        self.populate()
        QShortcut(QKeySequence("Ctrl+Z"),self,activated=self.canvas.undo)
        QShortcut(QKeySequence("Ctrl+Y"),self,activated=self.canvas.redo)
        QShortcut(QKeySequence("F7"),self,activated=self.toggle_grid)
        self.statusBar().showMessage("本地练习 · 无需联网 · 鼠标绘画")

    def populate(self):
        if not LIB.exists():return
        for category in sorted(LIB.iterdir()):
            if not category.is_dir():continue
            cat=QTreeWidgetItem([category.name]);self.tree.addTopLevelItem(cat)
            for folder in sorted(category.iterdir()):
                if folder.is_dir():
                    meta=folder/"meta.json";title=folder.name
                    if meta.exists():
                        try:title=json.loads(meta.read_text(encoding="utf-8")).get("title",title)
                        except Exception:pass
                    item=QTreeWidgetItem([title]);item.setData(0,256,str(folder));cat.addChild(item)
        self.tree.expandAll()

    def load_exercise(self,item,column):
        path=item.data(0,256)
        if not path:return
        folder=Path(path);self.current=folder;self.step_index=0
        meta=json.loads((folder/"meta.json").read_text(encoding="utf-8"))
        steps=json.loads((folder/"steps.json").read_text(encoding="utf-8"))
        ref=folder/"ref.png"
        if ref.exists():self.canvas.load_reference_image(str(ref))
        self.title.setText(meta.get("title",folder.name))
        self.steps.setPlainText("\n".join(f"{s['n']}. {s['desc']}" for s in steps.get("steps",[])))
        self.progress.setValue(0);self.hint.setText("下一笔建议："+(steps.get("steps",[{"hint":"先观察整体轮廓。"}])[0].get("hint","先观察整体轮廓。")))

    def next_step(self):
        if not self.current:return
        data=json.loads((self.current/"steps.json").read_text(encoding="utf-8"))
        steps=data.get("steps",[])
        if self.step_index<len(steps):
            self.step_index+=1
            self.progress.setValue(int(self.step_index/max(1,len(steps))*100))
            if self.step_index<len(steps):self.hint.setText("下一笔建议："+steps[self.step_index].get("hint","继续观察参考线条。"))
            else:self.hint.setText("本练习步骤已完成，可以自评并继续练习。")

    def toggle_grid(self):
        self.canvas.show_grid=not self.canvas.show_grid;self.canvas.update()

if __name__=="__main__":
    app=QApplication(sys.argv);w=MainWindow();w.show();sys.exit(app.exec())
