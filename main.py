"""TkStudio — first UI prototype.

Run with: python main.py
Requires Python 3 with Tkinter (usually provided by the OS python-tk package).
"""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class TkStudio:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("TkStudio")
        self.root.geometry("1120x720")
        self.root.minsize(820, 540)

        self.selected: tk.Widget | None = None
        self.widgets: list[tk.Widget] = []

        self._build_toolbar()
        self._build_workspace()
        self._build_statusbar()

    def _build_toolbar(self) -> None:
        toolbar = ttk.Frame(self.root, padding=(8, 6))
        toolbar.pack(side=tk.TOP, fill=tk.X)

        ttk.Button(toolbar, text="新建").pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(toolbar, text="撤销").pack(side=tk.LEFT, padx=3)
        ttk.Button(toolbar, text="重做").pack(side=tk.LEFT, padx=3)
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(
            side=tk.LEFT, fill=tk.Y, padx=8
        )
        ttk.Button(toolbar, text="保存").pack(side=tk.LEFT, padx=3)

    def _build_workspace(self) -> None:
        workspace = ttk.Panedwindow(self.root, orient=tk.HORIZONTAL)
        workspace.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

        self.palette = ttk.Frame(workspace, padding=8, width=170)
        center = ttk.Frame(workspace, padding=8)
        self.properties = ttk.Frame(workspace, padding=8, width=230)

        workspace.add(self.palette, weight=0)
        workspace.add(center, weight=1)
        workspace.add(self.properties, weight=0)

        self._build_palette()
        self._build_preview(center)
        self._build_properties()

    def _build_palette(self) -> None:
        ttk.Label(self.palette, text="控件箱", font=("", 11, "bold")).pack(
            anchor=tk.W, pady=(0, 10)
        )
        for label, kind in (
            ("Label", "label"),
            ("Button", "button"),
            ("Entry", "entry"),
            ("Checkbutton", "check"),
        ):
            ttk.Button(
                self.palette,
                text=label,
                command=lambda value=kind: self.add_widget(value),
            ).pack(fill=tk.X, pady=3)

        ttk.Separator(self.palette).pack(fill=tk.X, pady=12)
        ttk.Label(
            self.palette,
            text="点击控件即可选中，
再在右侧修改属性。",
            justify=tk.LEFT,
        ).pack(anchor=tk.W)

    def _build_preview(self, parent: ttk.Frame) -> None:
        ttk.Label(parent, text="设计区域", font=("", 11, "bold")).pack(
            anchor=tk.W, pady=(0, 8)
        )

        surface = ttk.Frame(parent, relief=tk.GROOVE, padding=1)
        surface.pack(fill=tk.BOTH, expand=True)

        self.preview = tk.Frame(surface, background="#f4f4f4")
        self.preview.pack(fill=tk.BOTH, expand=True)

        # This is deliberately a plain client-area host, not a fake native
        # title bar. Native decorated-window embedding is a separate platform
        # integration task and is not claimed by this first prototype.
        self.empty_hint = tk.Label(
            self.preview,
            text="从左侧添加 Tkinter 控件",
            background="#f4f4f4",
            foreground="#777777",
            font=("", 12),
        )
        self.empty_hint.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

    def _build_properties(self) -> None:
        ttk.Label(
            self.properties, text="属性", font=("", 11, "bold")
        ).pack(anchor=tk.W, pady=(0, 10))

        ttk.Label(self.properties, text="控件类型").pack(anchor=tk.W)
        self.type_value = tk.StringVar(value="未选择")
        ttk.Label(
            self.properties, textvariable=self.type_value
        ).pack(anchor=tk.W, pady=(2, 12))

        ttk.Label(self.properties, text="文本").pack(anchor=tk.W)
        self.text_value = tk.StringVar()
        self.text_entry = ttk.Entry(
            self.properties, textvariable=self.text_value
        )
        self.text_entry.pack(fill=tk.X, pady=(2, 10))
        self.text_entry.bind("<Return>", self.apply_text)

        ttk.Button(
            self.properties, text="应用", command=self.apply_text
        ).pack(anchor=tk.E)

        ttk.Separator(self.properties).pack(fill=tk.X, pady=12)
        ttk.Label(
            self.properties,
            text="选择一个控件后，
可以在这里编辑它的文本属性。",
            justify=tk.LEFT,
        ).pack(anchor=tk.W)

    def _build_statusbar(self) -> None:
        status = ttk.Frame(self.root, padding=(8, 4))
        status.pack(side=tk.BOTTOM, fill=tk.X)
        ttk.Separator(self.root).pack(side=tk.BOTTOM, fill=tk.X)
        self.status_text = tk.StringVar(value="就绪")
        ttk.Label(status, textvariable=self.status_text).pack(side=tk.LEFT)
        self.size_text = tk.StringVar(value="设计区域")
        ttk.Label(status, textvariable=self.size_text).pack(side=tk.RIGHT)
        self.preview.bind("<Configure>", self._update_size)

    def _update_size(self, event: tk.Event) -> None:
        self.size_text.set(f"设计区域  {event.width} × {event.height}")

    def add_widget(self, kind: str) -> None:
        self.empty_hint.place_forget()

        if kind == "label":
            widget = tk.Label(self.preview, text="Label", background="#f4f4f4")
        elif kind == "button":
            widget = tk.Button(self.preview, text="Button")
        elif kind == "entry":
            widget = tk.Entry(self.preview)
            widget.insert(0, "Entry")
        else:
            variable = tk.BooleanVar(value=False)
            widget = tk.Checkbutton(
                self.preview,
                text="Checkbutton",
                variable=variable,
                background="#f4f4f4",
            )
            widget._studio_variable = variable  # keep the variable alive

        widget.place(x=24, y=24 + len(self.widgets) * 42)
        widget.bind("<Button-1>", lambda _event, item=widget: self.select(item))
        self.widgets.append(widget)
        self.select(widget)
        self.status_text.set(f"已添加 {kind}")

    def select(self, widget: tk.Widget) -> None:
        self.selected = widget
        self.type_value.set(widget.winfo_class())
        self.text_value.set(str(widget.cget("text")) if "text" in widget.keys() else "")
        self.status_text.set(f"已选择 {widget.winfo_class()}")

    def apply_text(self, _event: tk.Event | None = None) -> None:
        if self.selected is None:
            return
        if "text" not in self.selected.keys():
            self.status_text.set("当前控件没有 text 属性")
            return
        self.selected.configure(text=self.text_value.get())
        self.status_text.set("属性已应用")


def main() -> None:
    root = tk.Tk()
    TkStudio(root)
    root.mainloop()


if __name__ == "__main__":
    main()
