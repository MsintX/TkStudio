# 控件与属性矩阵

## 控件箱

| 分类 | 控件 | 当前工厂 |
|---|---|---|
| 基础 | Frame / Canvas / Label / Button / Entry / Text | 已接入 |
| 基础 | Message / Checkbutton / Radiobutton / Listbox | 已接入 |
| 基础 | Menubutton / OptionMenu | 已接入 |
| 输入 | Spinbox / Scale / Scrollbar | 已接入 |
| 容器 | LabelFrame / PanedWindow | 已接入 |
| ttk | Frame / Label / Button / Entry | 已接入 |
| ttk | Checkbutton / Radiobutton / Menubutton / Labelframe | 已接入 |
| ttk | Panedwindow / Scrollbar / Combobox / Spinbox | 已接入 |
| ttk | Notebook / Treeview / Progressbar / Scale | 已接入 |
| ttk | Separator / Sizegrip | 已接入 |

## 属性分组

检查器按运行时可用选项动态显示，分组规则如下：

- 外观：text、image、bitmap、foreground、background、font、anchor、justify、relief、borderwidth、highlight、padding、尺寸、wraplength。
- 布局：x、y、width、height、side、fill、expand、anchor、ipadx、ipady 等（仅当 Tk 对象实际提供对应选项时显示）。
- 状态：state、takefocus、cursor、highlightcolor、highlightbackground。
- 行为：command、variable、onvalue、offvalue、value、from、to、increment、orient、show、validate 等。
- 其他属性：控件实际暴露但未归入上述分组的全部选项。

## 与 XAML Sub 的对标方式

XAML Sub 的属性面板按控件类型显示属性。本项目采用相同的“控件专属属性 + 通用属性分组”方向，但 Tkinter 的选项集合与 WinUI 属性并不一一对应。不能直接复制 Width、Height、Margin、CornerRadius 等 XAML 属性名称并假设 Tkinter 原生支持。

后续应增加类型化编辑器：
- 布尔值：Checkbutton。
- 枚举值：Combobox。
- 颜色：颜色选择器。
- 字体：字体选择器。
- 数值：带范围验证的 Spinbox。
- 回调 / 变量：专门的绑定与事件面板。

本矩阵描述当前实现与规划边界，不表示所有 Tk 选项都已拥有专用编辑器。
