import os
import sys
import typing
from pathlib import Path
import ast
import string
import random

from zfile import ZFile
from log_stmt import LogStmt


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

