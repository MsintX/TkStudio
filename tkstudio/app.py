import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from .designer.canvas import DesignCanvas
from .properties.panel import PropertyPanel
from .widgets.catalog import CATEGORIES

class TkStudio:
    def __init__(self, root):
        self.root = root
        root.title("TkStudio")
        root.geometry("1360x820")
        root.minsize(980, 620)
        self.drag_kind = None
        self._toolbar()
        self._workspace()
        ttk.Separator(root).pack(fill=tk.X)
        self.status = tk.StringVar(value="就绪")
        ttk.Label(root, textvariable=self.status, padding=(8, 4)).pack(fill=tk.X)

    def _toolbar(self):
        bar = ttk.Frame(self.root, padding=(8, 6))
        bar.pack(fill=tk.X)
        for title, callback in (
            ("新建", self.new_document), ("打开", self.open_document),
            ("保存", self.save_document), ("撤销", lambda: self.set_status("撤销功能待接入")),
            ("重做", lambda: self.set_status("重做功能待接入")),
        ):
            ttk.Button(bar, text=title, command=callback).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Separator(bar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=7)
        ttk.Label(bar, text="TkStudio · Tkinter Designer").pack(side=tk.LEFT)

    def _workspace(self):
        split = ttk.Panedwindow(self.root, orient=tk.HORIZONTAL)
        split.pack(fill=tk.BOTH, expand=True, padx=8, pady=6)
        left, center, right = ttk.Frame(split, width=205, padding=7), ttk.Frame(split, padding=7), ttk.Frame(split, width=300, padding=7)
        split.add(left, weight=0)
        split.add(center, weight=1)
        split.add(right, weight=0)
        self._toolbox(left)
        self.design = DesignCanvas(center, self.on_select, self.set_status)
        self.design.pack(fill=tk.BOTH, expand=True)
        self.inspector = PropertyPanel(right, self.set_status)
        self.inspector.pack(fill=tk.BOTH, expand=True)

    def _toolbox(self, parent):
        ttk.Label(parent, text="控件箱", font=("", 12, "bold")).pack(anchor=tk.W, pady=(0, 7))
        query = tk.StringVar()
        search = ttk.Entry(parent, textvariable=query)
        search.pack(fill=tk.X, pady=(0, 7))
        search.insert(0, "")
        scroll_area = ttk.Frame(parent)
        scroll_area.pack(fill=tk.BOTH, expand=True)
        canvas = tk.Canvas(scroll_area, highlightthickness=0, width=185)
        scrollbar = ttk.Scrollbar(scroll_area, orient=tk.VERTICAL, command=canvas.yview)
        body = ttk.Frame(canvas)
        body.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=body, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.rows = []
        for category, items in CATEGORIES.items():
            ttk.Label(body, text=category, font=("", 10, "bold")).pack(anchor=tk.W, pady=(9, 3))
            for label, kind in items:
                row = ttk.Label(body, text=label, padding=(7, 5), relief=tk.FLAT)
                row.pack(fill=tk.X, pady=1)
                row.bind("<ButtonPress-1>", lambda _e, k=kind: self._begin_drag(k))
                row.bind("<ButtonRelease-1>", self._end_drag)
                self.rows.append((row, label.lower(), kind))
        query.trace_add("write", lambda *_: self._filter(query.get()))

    def _filter(self, query):
        q = query.strip().lower()
        for row, label, kind in self.rows:
            if q and q not in label and q not in kind:
                row.pack_forget()
            elif not row.winfo_manager():
                row.pack(fill=tk.X, pady=1)

    def _begin_drag(self, kind):
        self.drag_kind = kind
        self.set_status(f"拖动 {kind}：放到窗口实例中")

    def _end_drag(self, _event):
        if not self.drag_kind:
            return
        target = self.root.winfo_containing(self.root.winfo_pointerx(), self.root.winfo_pointery())
        if target and self.design.contains_widget(target):
            self.design.add_widget(self.drag_kind, self.root.winfo_pointerx(), self.root.winfo_pointery())
        else:
            self.set_status("请将控件拖到中间画布内的白色窗口实例")
        self.drag_kind = None

    def on_select(self, widget):
        self.inspector.load_widget(widget)

    def set_status(self, message):
        self.status.set(message)

    def new_document(self):
        if messagebox.askyesno("新建", "清空当前设计实例？"):
            self.design.clear()

    def open_document(self):
        path = filedialog.askopenfilename(filetypes=[("Python 文件", "*.py"), ("所有文件", "*.*")])
        if path:
            self.set_status(f"已选择：{path}（代码解析功能待接入）")

    def save_document(self):
        path = filedialog.asksaveasfilename(defaultextension=".py", filetypes=[("Python 文件", "*.py")])
        if path:
            self.set_status(f"已选择保存位置：{path}（代码生成器待接入）")

def main():
    root = tk.Tk()
    TkStudio(root)
    root.mainloop()
