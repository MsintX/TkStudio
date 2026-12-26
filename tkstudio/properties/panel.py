import tkinter as tk
from tkinter import ttk
from .schema import GROUPS, DESCRIPTIONS

class PropertyPanel(ttk.Frame):
    def __init__(self, parent, status):
        super().__init__(parent)
        self.status, self.widget = status, None
        ttk.Label(self, text="属性", font=("", 12, "bold")).pack(anchor=tk.W, pady=(0, 7))
        self.target = tk.StringVar(value="未选择对象")
        ttk.Label(self, textvariable=self.target).pack(anchor=tk.W, pady=(0, 8))
        self.canvas = tk.Canvas(self, highlightthickness=0)
        scroll = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.canvas.yview)
        self.body = ttk.Frame(self.canvas)
        self.body.bind("<Configure>", lambda _e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.body, anchor="nw")
        self.canvas.configure(yscrollcommand=scroll.set)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)

    def load_widget(self, widget):
        self.widget = widget
        for child in self.body.winfo_children():
            child.destroy()
        if widget is None:
            self.target.set("窗口实例")
            ttk.Label(self.body, text="窗口实例属性将在原生窗口宿主接入后开放。").pack(anchor=tk.W)
            return
        self.target.set(widget.winfo_class())
        available, handled = set(widget.keys()), set()
        for group, names in GROUPS.items():
            names = [n for n in names if n in available]
            if names:
                section = ttk.LabelFrame(self.body, text=group, padding=6)
                section.pack(fill=tk.X, pady=4)
                for name in names:
                    handled.add(name)
                    self._editor(section, name, widget.cget(name))
        remaining = sorted(available-handled)
        if remaining:
            section = ttk.LabelFrame(self.body, text="其他属性", padding=6)
            section.pack(fill=tk.X, pady=4)
            for name in remaining:
                self._editor(section, name, widget.cget(name))

    def _editor(self, parent, name, value):
        row = ttk.Frame(parent)
        row.pack(fill=tk.X, pady=2)
        ttk.Label(row, text=f"{DESCRIPTIONS.get(name, name)} ({name})").pack(anchor=tk.W)
        var = tk.StringVar(value=str(value))
        entry = ttk.Entry(row, textvariable=var)
        entry.pack(fill=tk.X, pady=(2, 3))
        entry.bind("<Return>", lambda _e, n=name, v=var: self.apply(n, v.get()))
        entry.bind("<FocusOut>", lambda _e, n=name, v=var: self.apply(n, v.get()))

    def apply(self, name, value):
        if self.widget is None:
            return
        try:
            self.widget.configure(**{name: value})
            self.status(f"已更新：{name}")
        except (tk.TclError, TypeError) as exc:
            self.status(f"{name} 无法应用：{exc}")
            self.load_widget(self.widget)
