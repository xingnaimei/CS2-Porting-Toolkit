# CS2 Porting Toolkit

首个工具用于在移植角色材质时查找本地缺失的贴图。只读扫描，不需要启动游戏。当前版本不转换模型。

## 使用

用 Python 3.10 或更高版本运行，无第三方依赖。传入包含 materials 目录的内容根目录。

```powershell
python check_vmat.py "D:\example\content\my_addon"
python -B -m unittest -v
```

检查器递归扫描 UTF-8 文本 .vmat 文件，识别形如 `"TextureColor" "materials/coat.png"` 的单行键值，按根目录查找文件。输出材质文件名、行号和异常路径。返回码 0 表示识别到引用且未发现问题，1 表示发现问题，2 表示参数错误或没有可检查的引用。

只检查双引号包围、键名以 Texture 开头且路径含扩展名的引用。不解析完整材质语法、编译资源或游戏内挂载的资源。某些共享贴图可能仅在游戏内可用，本地缺失需要人工复核。
