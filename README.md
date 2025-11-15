# zlog

A Python-based static log analyzer that parses codebases to extract and catalog static log statements.

## What is zlog?

zlog is a tool that scans Python codebases to identify static `print()` statements and generates unique identifiers for each one. It creates a key-value mapping file that associates random hash keys with the log messages found in your code.

## What does zlog do?

zlog performs the following operations:

1. **Scans Python files**: Recursively walks through a specified directory to find all Python files (`.py` extension)
2. **Parses code using AST**: Uses Python's Abstract Syntax Tree (AST) module to analyze the code structure
3. **Identifies static logs**: Extracts all `print()` statements that contain static string constants (not dynamic/formatted strings)
4. **Generates unique keys**: Creates a random 6-character alphanumeric hash for each log statement
5. **Creates mapping file**: Saves the mappings to `key-value.txt` in the format: `<hash> <log_message>`

## Use Cases

- **Log cataloging**: Create an inventory of all static log messages in your codebase
- **Log tracking**: Track and manage log statements across multiple files
- **Log identification**: Assign unique identifiers to log messages for reference or indexing

## Usage

```bash
python parser.py <path_to_codebase> [extension]
```

### Examples

```bash
# Scan a Python codebase in the current directory
python src/parser.py /path/to/your/code

# Scan a specific directory
python src/parser.py /home/user/myproject
```

### Output

The tool generates two outputs:

1. **Console output**: A summary report showing:
   - Number of files processed
   - Total log statements found
   - Details of each log statement (content, line number, file location)

2. **key-value.txt file**: A mapping file with format:
   ```
   abc123 Application starting...
   def456 Database connection established
   ghi789 Processing complete
   ```

## Technical Details

### Components

- **LogStmt**: Represents a single log statement with metadata (content, line number, static/dynamic flag, multiline flag)
- **ZFile**: Represents a Python file and contains all log statements found within it
- **Parser**: Main orchestrator that scans directories, processes files, and generates the mapping file

### Limitations

- Only detects static `print()` statements with constant string arguments
- Does not process formatted strings (f-strings) or dynamic log messages
- Skips multiline log messages and empty strings
- Currently only supports Python files (`.py` extension)

## Requirements

- Python 3.7+
- Standard library modules: `os`, `sys`, `typing`, `pathlib`, `ast`, `string`, `random`
