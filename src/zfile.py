from pathlib import Path
import ast
from log_stmt import LogStmt


class ZFile:
    def __init__(self, zfile_path: str):
        self.zfile_path = zfile_path
        self.log_stmts:list[LogStmt] = []


    def get_log_stmt(self):
        file_code = ''
        with open(self.zfile_path, 'r') as f:
            file_code = f.read()

        tree = ast.parse(file_code)
        # print(ast.dump(tree, indent=2))

        node_calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
        
        for node in node_calls:
            print('--------------------------')
            print(ast.dump(node, indent=4))
            if hasattr(node, 'func') and hasattr(node, 'args'):
                # to get the staic logs I should check that length node.args of 1 and has only ast.Constant
                if hasattr(node.func, 'id') and node.func.id == 'print' and len(node.args) == 1:
                    for arg in node.args:
                        if isinstance(arg, ast.Constant):
                            # print(f'ast.Constant ==> {arg.value}')
                            if '\n' in str(arg.value) or len(str(arg.value)) == 0:
                                pass
                                # self.log_stmts.append(LogStmt(arg.value, arg.lineno, is_static=True, is_multiline=True))
                            else:
                                self.log_stmts.append(LogStmt(arg.value, arg.lineno, is_static=True, is_multiline=False))
                        # if isinstance(arg, ast.JoinedStr):
                        #     for i, value in enumerate(arg.values):
                        #         if isinstance(value, ast.Constant):
                        #             print(f'constant N: {i} with value : {value.value}')
                        #         if isinstance(value, ast.FormattedValue):
                        #             print(f'fomatte value: {value.value.value}')

        # order the logs based on the line number

        self.log_stmts = sorted(self.log_stmts, key=lambda x: x.line_number)
        
    def __str__(self):
        if not self.log_stmts:
            return f"ZFile('{self.zfile_path}') - No log statements found"
        
        result = f"ZFile: {self.zfile_path}\n"
        result += f"  Found {len(self.log_stmts)} log statement(s):\n"

        for i, stmt in enumerate(self.log_stmts, 1):
            result += f"    {i}. {stmt}\n"
        
        return result

