import tkinter as tk
from tkinter import ttk

FACTORIES = {
    "frame": lambda p: tk.Frame(p, width=180, height=90, bd=1, relief=tk.SOLID),
    "canvas": lambda p: tk.Canvas(p, width=180, height=90, background="#eeeeee"),
    "label": lambda p: tk.Label(p, text="Label", padx=8, pady=4),
    "button": lambda p: tk.Button(p, text="Button"),
    "entry": lambda p: tk.Entry(p),
    "text": lambda p: tk.Text(p, width=24, height=5),
    "message": lambda p: tk.Message(p, text="Message", width=160),
    "checkbutton": lambda p: tk.Checkbutton(p, text="Checkbutton"),
    "radiobutton": lambda p: tk.Radiobutton(p, text="Radiobutton"),
    "listbox": lambda p: tk.Listbox(p, height=4),
    "menubutton": lambda p: tk.Menubutton(p, text="Menu"),
    "spinbox": lambda p: tk.Spinbox(p, from_=0, to=100),
    "scale": lambda p: tk.Scale(p, from_=0, to=100, orient=tk.HORIZONTAL),
    "scrollbar": lambda p: tk.Scrollbar(p),
    "labelframe": lambda p: tk.LabelFrame(p, text="LabelFrame", width=190, height=100),
    "panedwindow": lambda p: tk.PanedWindow(p, width=200, height=90),
    "ttk_frame": lambda p: ttk.Frame(p, width=180, height=90),
    "ttk_label": lambda p: ttk.Label(p, text="Label"),
    "ttk_button": lambda p: ttk.Button(p, text="Button"),
    "ttk_entry": lambda p: ttk.Entry(p),
    "ttk_checkbutton": lambda p: ttk.Checkbutton(p, text="Checkbutton"),
    "ttk_radiobutton": lambda p: ttk.Radiobutton(p, text="Radiobutton"),
    "ttk_menubutton": lambda p: ttk.Menubutton(p, text="Menu"),
    "ttk_labelframe": lambda p: ttk.Labelframe(p, text="Labelframe", width=190, height=100),
    "ttk_panedwindow": lambda p: ttk.Panedwindow(p, width=200, height=90),
    "ttk_scrollbar": lambda p: ttk.Scrollbar(p, orient=tk.VERTICAL),
    "combobox": lambda p: ttk.Combobox(p, values=("Item 1", "Item 2", "Item 3")),
    "ttk_spinbox": lambda p: ttk.Spinbox(p, from_=0, to=100),
    "notebook": lambda p: ttk.Notebook(p, width=220, height=110),
    "treeview": lambda p: ttk.Treeview(p, columns=("value",), show="headings", height=4),
    "progressbar": lambda p: ttk.Progressbar(p, value=60, maximum=100),
    "ttk_scale": lambda p: ttk.Scale(p, from_=0, to=100),
    "separator": lambda p: ttk.Separator(p, orient=tk.HORIZONTAL),
    "sizegrip": lambda p: ttk.Sizegrip(p),
}

def create_widget(parent, kind):
    if kind == "optionmenu":
        variable = tk.StringVar(value="Option 1")
        widget = tk.OptionMenu(parent, variable, "Option 1", "Option 2", "Option 3")
        widget._studio_variable = variable
        return widget
    if kind not in FACTORIES:
        raise ValueError(f"Unsupported widget: {kind}")
    widget = FACTORIES[kind](parent)
    if kind == "treeview":
        widget.heading("value", text="Value")
        widget.insert("", "end", values=("Item",))
    elif kind == "notebook":
        widget.add(ttk.Frame(widget), text="Tab 1")
    return widget
