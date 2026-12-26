# TkStudio

**用 Tk 写，设计 Tk。**

TkStudio 是面向 Tkinter 的可视化界面设计器。编辑器布局与交互参考 XAML Sub：左侧控件箱、中间设计画布、右侧属性检查器。

## 运行

```bash
python main.py
# 或
python -m tkstudio
```

Arch Linux / Garuda Linux：

```bash
sudo pacman -S tk
```

## 当前原型（0.2.0）

- 左侧控件箱按类别列出 Tk / ttk 控件，支持搜索。
- 按住控件并拖到中间画布中的白色设计实例即可创建控件。
- 设计实例内部是真正的 Tkinter 控件，不是 Canvas 绘制的控件图片。
- 右侧属性检查器读取当前控件真实支持的 `keys()`，按外观、布局、状态、行为和其他属性分组。
- 顶部工具栏与底部状态栏。
- 设计实例可通过右下角手柄调整尺寸。

## 控件范围

| 类别 | 控件 |
|---|---|
| 基础 | Frame、Label、Button、Entry、Text、Message、Checkbutton、Radiobutton、Listbox、Menubutton |
| 输入 | Spinbox、Scale、Scrollbar |
| 容器 | LabelFrame、PanedWindow |
| ttk | Frame、Label、Button、Entry、Checkbutton、Radiobutton、Combobox、Spinbox、Notebook、Treeview、Progressbar、Scale、Separator、Sizegrip |

## 文件结构

```text
main.py
tkstudio/
  app.py
  designer/canvas.py
  properties/{panel,schema}.py
  widgets/{catalog,factory}.py
  platform/window_host.py
docs/
  ARCHITECTURE.md
  CONTROL_MATRIX.md
tests/
  test_catalog.py
```

## 关于窗口实例

当前画布中承载的是实际 Tkinter Frame 和真实控件树。**它还不是带系统标题栏、最小化/最大化/关闭按钮和原生边框的 Toplevel 窗口。** Tkinter 没有跨平台 API 能把完整装饰的顶层窗口嵌入 Canvas；Windows、X11、Wayland 都需要单独的原生窗口适配。项目不会用 Canvas 假画标题栏来声称完成了这项功能。

这是 0.2.0 的明确边界。真正的原生窗口实例嵌入是后续核心工作，而不是已完成能力。

## 当前未实现

- 完整原生装饰窗口嵌入与标题栏拖动。
- 全量 Tk / ttk 属性编辑器（目前是动态读取选项并以通用编辑器呈现）。
- 属性类型专用编辑器、事件编辑器。
- 撤销 / 重做、项目文件解析、Python 代码生成与保存。
- 完整的 pack / grid / place 布局管理器编辑。

详细范围见 [架构说明](docs/ARCHITECTURE.md)、[控件与属性矩阵](docs/CONTROL_MATRIX.md) 和 [更新日志](CHANGELOG.md)。
