# -*- coding: utf-8 -*-
"""
mdb/gdb 互转工具（完整版）
基于 ArcMap 10.8 的 Python 2.7 + arcpy
使用 XML 工作空间文档保持目录结构完全一致
"""
import os
import sys
import time
import arcpy


def log(message):
    """打印带时间戳的日志到控制台"""
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    line = u"[{0}] {1}".format(timestamp, message)

    # 处理 Python 2.7 在 stdout 被重定向时的编码问题
    try:
        print(line)
    except UnicodeEncodeError:
        try:
            print(line.encode('gbk', 'replace'))
        except Exception:
            pass


def get_safe_name(path):
    """从路径中提取不带后缀的文件名"""
    return os.path.splitext(os.path.basename(path))[0]


def delete_if_exists(path):
    """如果目标已存在，先删除"""
    if arcpy.Exists(path):
        log(u"删除已存在的目标: " + path)
        arcpy.Delete_management(path)


def convert(input_path):
    """执行 mdb/gdb 互转"""
    input_path = os.path.abspath(input_path)
    
    if not os.path.exists(input_path):
        raise IOError(u"输入路径不存在: " + input_path)
    
    input_lower = input_path.lower()
    output_dir = os.path.dirname(input_path)
    base_name = get_safe_name(input_path)
    
    if input_lower.endswith('.mdb'):
        # mdb -> gdb
        output_path = os.path.join(output_dir, base_name + u'.gdb')
        log(u"检测到 Personal Geodatabase (.mdb)")
        log(u"目标: " + output_path)
        delete_if_exists(output_path)
        log(u"正在创建 File Geodatabase...")
        arcpy.CreateFileGDB_management(output_dir, base_name)
    
    elif input_lower.endswith('.gdb'):
        # gdb -> mdb
        output_path = os.path.join(output_dir, base_name + u'.mdb')
        log(u"检测到 File Geodatabase (.gdb)")
        log(u"目标: " + output_path)
        delete_if_exists(output_path)
        log(u"正在创建 Personal Geodatabase...")
        arcpy.CreatePersonalGDB_management(output_dir, base_name)
    
    else:
        raise ValueError(u"输入文件必须是 .mdb 或 .gdb: " + input_path)
    
    # 临时 XML 文件路径
    xml_file = os.path.join(output_dir, base_name + u'_temp_xmlworkspace.xml')
    
    try:
        log(u"正在导出 XML 工作空间文档...")
        arcpy.ExportXMLWorkspaceDocument_management(
            input_path,
            xml_file,
            "DATA",
            "BINARY",
            "METADATA"
        )
        xml_size = os.path.getsize(xml_file)
        log(u"XML 导出完成，大小: {0:.2f} MB".format(xml_size / 1024.0 / 1024.0))
        
        log(u"正在导入到目标数据库...")
        arcpy.ImportXMLWorkspaceDocument_management(output_path, xml_file, "DATA")
        log(u"导入完成")
        
    finally:
        if os.path.exists(xml_file):
            try:
                os.remove(xml_file)
                log(u"已清理临时 XML 文件")
            except Exception as e:
                log(u"清理临时 XML 文件失败: " + unicode(e))
    
    return output_path


def main():
    if len(sys.argv) < 2:
        print(u"用法: mdb_gdb_converter.py <输入的mdb或gdb路径>")
        sys.exit(1)
    
    # Python 2.7 命令行参数是字节串，按系统默认编码（中文通常为 GBK）解码
    input_path = sys.argv[1]
    if isinstance(input_path, str):
        try:
            input_path = input_path.decode('utf-8')
        except UnicodeDecodeError:
            input_path = input_path.decode('gbk')
    
    log(u"开始转换: " + input_path)
    
    try:
        output_path = convert(input_path)
        log(u"转换成功完成")
        log(u"输出路径: " + output_path)
    except Exception as e:
        log(u"转换失败: " + unicode(e))
        sys.exit(1)


if __name__ == '__main__':
    main()
