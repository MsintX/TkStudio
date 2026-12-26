# TkStudio 架构

## 设计目标

界面结构借鉴 XAML Sub 的编辑器工作流：

1. 工具箱负责发现和拖放控件。
2. 设计画布承载实际 Tkinter 对象。
3. 属性检查器读取选中对象的运行时选项。
4. 文件模型、布局模型、代码生成器应与 UI 分离。

## 当前模块

- `app.py`：主窗口、工具栏、控件箱与拖放协调。
- `widgets/catalog.py`：控件分类和显示名称。
- `widgets/factory.py`：真实 Tk / ttk 控件创建。
- `designer/canvas.py`：设计画布、控件宿主、选中和实例缩放。
- `properties/schema.py`：属性分组及中文说明。
- `properties/panel.py`：从控件自身读取可用属性并创建编辑器。
- `platform/window_host.py`：平台能力探测入口。

## 画布与实例

Canvas 只负责设计器工作区与承载位置；白色实例容器是实际 Tk Frame，控件由 Tk / ttk 创建并作为其子控件。控件本身不是 Canvas item。

当前实例容器不等于带系统装饰的 Toplevel。要实现完整标题栏与原生非客户区，需要平台后端。不能通过给 Frame 画一个标题栏来替代用户要求的系统装饰。

## 后续模块边界

- `platform/windows.py`：Win32 HWND / 非客户区实验。
- `platform/x11.py`：X11 reparenting 与窗口管理器兼容性实验。
- `platform/wayland.py`：能力检测及明确降级。
- `model/document.py`：文档与控件树模型。
- `codegen/python.py`：从模型生成可运行 Python。
- `history/undo.py`：命令式撤销/重做。
- `properties/editors.py`：颜色、字体、布尔、枚举、数值等专用属性编辑器。

## 重要原则

- 不把 Canvas 绘制物伪装成真实 Tk 控件。
- 不把 Frame 冒充成完整装饰的原生窗口。
- 属性必须先确认控件实际支持，再允许编辑。
- 对无法安全写回的选项显示错误，不静默吞掉。
