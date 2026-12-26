import tkinter as tk
from tkinter import ttk
from ..widgets.factory import create_widget


class DesignCanvas(ttk.Frame):
    """A canvas containing a real Tkinter preview widget tree."""

    def __init__(self, parent, on_select, status):
        super().__init__(parent)
        self.on_select, self.status = on_select, status
        ttk.Label(self, text="设计画布", font=("", 11, "bold")).pack(
            anchor=tk.W, pady=(0, 7)
        )
        self.canvas = tk.Canvas(self, background="#777777", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.instance = tk.Frame(
            self.canvas, background="#ffffff", bd=1, relief=tk.SOLID
        )
        self.instance_id = self.canvas.create_window(
            34, 34, window=self.instance, anchor="nw", width=560, height=420
        )
        self.instance.bind("<Button-1>", lambda _e: self.on_select(None))
        self.canvas.bind("<Configure>", self._position_grip)

        # Tk cursor names differ between window systems. "bottom_right_corner"
        # is a standard X11 cursor name (unlike the unsupported "size_nw_se").
        self.grip = ttk.Label(
            self.canvas, text="◢", cursor="bottom_right_corner", padding=0
        )
        self.grip.bind("<ButtonPress-1>", self._start_resize)
        self.grip.bind("<B1-Motion>", self._resize)
        self._last = (0, 0)
        self.widgets = []

    def contains_widget(self, widget):
        while widget is not None:
            if widget is self.instance or widget is self.canvas:
                return True
            widget = getattr(widget, "master", None)
        return False

    def add_widget(self, kind, screen_x, screen_y):
        x = screen_x - self.instance.winfo_rootx()
        y = screen_y - self.instance.winfo_rooty()
        try:
            widget = create_widget(self.instance, kind)
            widget.place(x=max(4, x), y=max(4, y))
            widget.bind(
                "<Button-1>", lambda _e, w=widget: self.on_select(w), add="+"
            )
            self.widgets.append(widget)
            self.on_select(widget)
            self.status(f"已放置 {widget.winfo_class()}")
        except Exception as exc:
            self.status(f"创建失败：{exc}")

    def _position_grip(self, _event=None):
        self.grip.place(
            x=self.instance.winfo_x() + self.instance.winfo_width() - 13,
            y=self.instance.winfo_y() + self.instance.winfo_height() - 13,
        )

    def _start_resize(self, event):
        self._last = (event.x_root, event.y_root)

    def _resize(self, event):
        dx = event.x_root - self._last[0]
        dy = event.y_root - self._last[1]
        self._last = (event.x_root, event.y_root)
        self.canvas.itemconfigure(
            self.instance_id,
            width=max(240, self.instance.winfo_width() + dx),
            height=max(160, self.instance.winfo_height() + dy),
        )
        self._position_grip()

    def clear(self):
        for child in self.instance.winfo_children():
            child.destroy()
        self.widgets.clear()
        self.on_select(None)
