"""
zlog - A static log analyzer for Python codebases.

This module provides tools to scan Python files, extract static print statements,
and generate unique identifiers for each log message.
"""

import os
import sys
import typing
from pathlib import Path
import ast
import string
import random

class LogStmt:
    """
    Represents a single log statement found in the code.
    
    Attributes:
        content (str): The actual log message text
        line_number (int): Line number where the log statement appears
        is_static (bool): Whether the log uses a static string (True) or dynamic formatting (False)
        is_multiline (bool): Whether the log message spans multiple lines
        map_key (str): Unique 6-character hash identifier for this log statement
    """
    def __init__(self, content: str, line_number: int, is_static:bool, is_multiline: bool):
        self.content = content
        self.line_number = line_number
        self.is_static = is_static
        self.is_multiline = is_multiline
        self.map_key = ''
    
    def calc_hash(self):
        """
        Generate a random 6-character alphanumeric hash key for this log statement.
        
        Returns:
            str: A random 6-character string using letters and digits
        """
        # generata a random hash key let\s say always 6 chars and save it into a file.
        length = 6
        random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
        self.map_key  = random_string
        return random_string
    
    def save_key(self):
        """
        Save the hash key and log content to the key-value.txt file.
        Generates a hash if one doesn't exist yet.
        Format: '<hash> <content>'
        """
        self.calc_hash()
        with open('key-value.txt', 'a') as f:
            f.write(f'{self.map_key} {self.content}\n')

    def __str__(self):
        return (f"LogStmt(content='{self.content}', "
                    f"line={self.line_number}, "
                    f"static={self.is_static}, "
                    f"multiline={self.is_multiline})")

class ZFile:
    """
    Represents a Python source file being analyzed.
    
    Attributes:
        zfile_path (str): Absolute path to the Python file
        log_stmts (list[LogStmt]): List of log statements found in this file
    """
    def __init__(self, zfile_path: str):
        self.zfile_path = zfile_path
        self.log_stmts:list[LogStmt] = []


    def get_log_stmt(self):
        """
        Parse the Python file using AST to extract static print statements.
        
        Identifies print() calls with constant string arguments and creates
        LogStmt objects for each one. Skips multiline strings and empty strings.
        Results are sorted by line number.
        """
        file_code = ''
        with open(self.zfile_path, 'r') as f:
            file_code = f.read()

        tree = ast.parse(file_code)
        # print(ast.dump(tree, indent=2))

        node_calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
        
        for node in node_calls:
            if hasattr(node, 'func') and hasattr(node, 'args'):
                # to get the staic logs I should check that length node.args of 1 and has only ast.Constant
                if hasattr(node.func, 'id') and node.func.id == 'print' and len(node.args) == 1:
                    for arg in node.args:
                        if isinstance(arg, ast.Constant):
                            # print(f'ast.Constant ==> {arg.value}')
                            if '\n' in str(arg.value) or len(str(arg.value)) == 0:
                                pass
                                # self.log_stmts.append(LogStmt(arg.value, arg.lineno, True, True))
                            else:
                                self.log_stmts.append(LogStmt(arg.value, arg.lineno, True, False))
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



class Parser:
    """
    Main parser class that scans a codebase for static log statements.
    
    Attributes:
        code_base_path (str): Root directory path to scan
        extention_type (str): File extension to look for (default: '.py')
        z_files (list[ZFile]): List of all Python files found and processed
    """
    def __init__(self, codebae_path, extention_type: str='.py'):
        self.code_base_path = codebae_path
        self.extention_type = extention_type
        self.z_files:list[ZFile] = []

    def get_cb_files(self):
        """
        Recursively scan the codebase directory for files with the specified extension.
        
        Creates a ZFile object for each file found.
        Exits with error code 1 if the path is invalid.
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
        """
        Execute the full parsing workflow.
        
        Steps:
        1. Scan for all files in the codebase
        2. Extract log statements from each file
        3. Generate unique hash keys and save to key-value.txt
        """
        # get all files in the code base path
        self.get_cb_files()

        # iterate through each file and get the log statements
        for zfile in self.z_files:
            zfile.get_log_stmt()

        for zfile in self.z_files:
            for log in zfile.log_stmts:
                log.save_key()

    def __str__(self):
        total_logs = sum(len(zfile.log_stmts) for zfile in self.z_files)
        
        result = f"\n{'='*60}\n"
        result += f"ZLOG PARSER RESULTS\n"
        result += f"{'='*60}\n"
        result += f"Code base path: {self.code_base_path}\n"
        result += f"Extension type: {self.extention_type}\n"
        result += f"Files processed: {len(self.z_files)}\n"
        result += f"Total log statements: {total_logs}\n"
        result += f"{'='*60}\n\n"
        
        if self.z_files:
            for zfile in self.z_files:
                if zfile.log_stmts:  # Only show files with log statements
                    result += str(zfile) + "\n"
        else:
            result += "No files found.\n"
            
        return result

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

