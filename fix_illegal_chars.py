#!/usr/bin/env python3
import os
import re
import sys

def fix_file(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # 修复 ?? variable = 的格式
    # 匹配模式：?? 变量名 = 值;
    pattern = r'(\s*)\?\?(\s+)([a-zA-Z_][a-zA-Z0-9_]*)(\s*)=(\s*)([^;]+;)'
    
    def replace_match(match):
        indent = match.group(1)
        space1 = match.group(2)
        var_name = match.group(3)
        space2 = match.group(4)
        equals = match.group(5)
        value = match.group(6)
        
        # 根据值推断类型
        value_clean = value.strip()
        
        # 检查是否是数字
        if value_clean.replace('.', '', 1).isdigit() or (value_clean.startswith('-') and value_clean[1:].replace('.', '', 1).isdigit()):
            var_type = 'int' if '.' not in value_clean else 'float'
        # 检查是否是字符串
        elif value_clean.startswith('"') and value_clean.endswith('"'):
            var_type = 'String'
        # 检查是否是布尔值
        elif value_clean in ['true', 'false']:
            var_type = 'boolean'
        # 检查是否是null
        elif value_clean == 'null':
            var_type = 'Object'
        # 检查是否是变量或方法调用
        elif re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*(\.[a-zA-Z_][a-zA-Z0-9_]*)*\(.*\)$', value_clean):
            # 方法调用，需要根据上下文推断类型
            var_type = 'Object'
        elif re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', value_clean.split('(')[0]):
            # 变量名
            var_type = 'Object'
        else:
            var_type = 'Object'
        
        return f'{indent}{var_type}{space1}{var_name}{space2}={equals}{value}'
    
    new_content = re.sub(pattern, replace_match, content)
    
    # 修复 ?? variable; 的格式（没有赋值）
    pattern2 = r'(\s*)\?\?(\s+)([a-zA-Z_][a-zA-Z0-9_]*)(\s*);'
    new_content = re.sub(pattern2, r'\1Object\2\3\4;', new_content)
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True
    return False

def main():
    # 获取所有需要修复的文件
    import subprocess
    result = subprocess.run(['grep', '-r', '-l', '^\s*??', 'app/src/main/java', '--include=*.java'], 
                          capture_output=True, text=True)
    
    files = result.stdout.strip().split('\n')
    files = [f for f in files if f]  # 移除空行
    
    print(f"找到 {len(files)} 个需要修复的文件")
    
    fixed_count = 0
    for filepath in files:
        if os.path.exists(filepath):
            print(f"修复文件: {filepath}")
            if fix_file(filepath):
                fixed_count += 1
                print(f"  已修复")
            else:
                print(f"  无需修复")
    
    print(f"\n总共修复了 {fixed_count} 个文件")

if __name__ == '__main__':
    main()
