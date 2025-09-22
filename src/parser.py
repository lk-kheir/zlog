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
        file path {self.file_path}
        line number {self.line_number}
        is static {self.is_static}
        is multiline {self.is_multiline}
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
        print(ast.dump(tree, indent=2))

        node_calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
        
        for node in node_calls:
            if hasattr(node, 'func') and hasattr(node, 'args'):
                if hasattr(node.func, 'id') and node.func.id == 'print':
                    for arg in node.args:
                        if isinstance(arg, ast.Constant):
                            print(f'ast.Constant ==> {arg.value}')
                            self.log_stmts.append(LogStmt(arg.value, arg.lineno, True, '\n' in arg.value))
                        # if isinstance(arg, ast.JoinedStr):
                        #     for i, value in enumerate(arg.values):
                        #         if isinstance(value, ast.Constant):
                        #             print(f'constant N: {i} with value : {value.value}')
                        #         if isinstance(value, ast.FormattedValue):
                        #             print(f'fomatte value: {value.value.value}')

        
    def __str__(self):
        return f"""
        file path {self.zfile_path}
        {'\n\t'.join(str(x) for x in self.log_stmts)}
    """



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

    def run(self):
        self.get_cb_files()
        for zfile in self.z_files:
            zfile.get_log_stmt()

    def __str__(self):
        return f"""

    code base path {self.code_base_path}
    extention type {self.extention_type}
    {'\n\t'.join(x.zfile_path for x in self.z_files)}
    {'\n\t'.join(str(x) for x in self.z_files)}

"""

if __name__ == '__main__':

    if len(sys.argv) < 2:
        print("Provide the path to your source code")
        print("python parser.py /home/your_code_base" \
        "" \
        "<your_extension>")
        sys.exit(1)
    
    p = Parser(sys.argv[1], '.py')
    p.run()
    print(p)

