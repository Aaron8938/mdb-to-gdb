# mdb-gdb 互转工具

基于 ArcMap 10.8 的 Python 2.7 + arcpy 实现的 Personal Geodatabase（.mdb）与 File Geodatabase（.gdb）双向转换小工具。

## 功能

- 支持 `.mdb` → `.gdb`
- 支持 `.gdb` → `.mdb`
- 完整保留数据库目录结构，包括要素数据集（Feature Dataset）、要素类（Feature Class）、独立表（Table）、关系类（Relationship Class）等
- 双击 `convert.bat` 即可使用，自动输出到源文件同目录

## 环境要求

- Windows 操作系统
- 已安装 ArcMap 10.8（或类似版本）
- 安装路径下存在 Python 2.7 解释器：
  ```
  C:\Python27\ArcGIS10.8\python.exe
  ```
- 该 Python 环境已包含 `arcpy` 模块

## 文件说明

| 文件 | 说明 |
| --- | --- |
| `convert.bat` | 启动脚本，双击运行，提示输入 mdb/gdb 路径 |
| `mdb_gdb_converter.py` | 核心转换脚本，由 bat 调用 |

## 使用方法

1. 将 `convert.bat` 和 `mdb_gdb_converter.py` 放在同一目录下。
2. 双击 `convert.bat`。
3. 按提示输入需要转换的 `.mdb` 或 `.gdb` 完整路径，例如：
   ```
   D:\数据\示例.mdb
   ```
4. 等待转换完成，输出文件会生成在源文件同目录下，文件名相同，后缀自动替换。

## 转换原理

使用 arcpy 的 `ExportXMLWorkspaceDocument_management` 和 `ImportXMLWorkspaceDocument_management` 工具，通过 XML 工作空间文档完整导出/导入数据库 schema 与数据，从而保证源库与目标库结构一致。

## 注意事项

- 如果同目录下已存在同名输出文件，会先删除再重新生成。
- Personal Geodatabase（.mdb）有 2GB 大小限制，若源 gdb 数据超过 2GB，转 mdb 会失败。
- 转换过程中会生成临时 XML 文件，完成后自动删除。
- 路径支持中文，bat 文件使用 GBK 编码保存。

## 示例

输入：
```
D:\数据\示例.mdb
```

输出：
```
D:\数据\示例.gdb
```
