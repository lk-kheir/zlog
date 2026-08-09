import random
import  string


class LogStmt:
    def __init__(self, content: str, line_number: int, is_static:bool, is_multiline: bool):
        self.content = content
        self.line_number = line_number
        self.is_static = is_static
        self.is_multiline = is_multiline
        self.map_key = ''
    
    def calc_hash(self):
        # generata a random hash key let\s say always 6 chars and save it into a file.
        length = 6
        random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
        self.map_key  = random_string
        return random_string
    
    def save_key(self):
        self.calc_hash()
        with open('key-value.txt', 'a') as f:
            f.write(f'{self.map_key} {self.content}\n')

    def __str__(self):
        return (f"LogStmt(content='{self.content}', "
                    f"line={self.line_number}, "
                    f"static={self.is_static}, "
                    f"multiline={self.is_multiline}), " 
                    f"mapkey={self.map_key}"
                )
