import os
import sys
import typing
from pathlib import Path
import ast

class LogStmt:
    def __init__(self, file_path: str, line_number: int, is_static:bool, is_multiline: bool):
        self.file_path = file_path
        self.line_number = line_number
        self.is_static = is_static
        self.is_multiline = is_multiline

    def __str__(self):
            return f"""
    ********* ZLOG LogStmt *********
        file path {self.file_path}
        line number {self.line_number}
        is static {self.is_static}
        is multiline {self.is_multiline}
    ********* ZLOG LogStmt *********
    """

class ZFile:
    def __init__(self, zfile_path: str):
        self.zfile_path = zfile_path
        self.log_stmts:list[LogStmt] = []


    def get_log_stmt(self):
        file_code = ''
        with open(self.zfile_path, 'r') as f:
            file_code = f.read()

        tree = ast.parse(file_code)
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id == "print":
                print("found a print")
        # print(ast.dump(tree, indent=2))


class Parser:
    def __init__(self, codebae_path, extention_type: str='.py'):
        self.code_base_path = codebae_path
        self.extention_type = extention_type
        self.z_files:list[ZFile] = []

    def get_cb_files(self):
        """
        Itereate through the code bease an return all files
        """
        try:
            p = Path(self.code_base_path)
            for x in p.glob(f"**/*{self.extention_type}"):
                self.z_files.append(ZFile(x.as_posix()))
        except Exception as e:
            print(e)
            print("check code base path provided")
            sys.exit(1)

    def __str__(self):
        return f"""
********* ZLOG Parser *********
    code base path {self.code_base_path}
    extention type {self.extention_type}
    {'\n\t'.join(x.zfile_path for x in self.z_files)}
********* ZLOG Parser *********
"""

if __name__ == '__main__':
    print("Welcome to zlog")

    if len(sys.argv) < 2:
        print("Provide the path to your source code")
        print("python parser.py /home/your_code_base")
        sys.exit(1)
    
    p = Parser(sys.argv[1], '.py')
    p.get_cb_files()
    print(p)
    p.z_files[1].get_log_stmt()

