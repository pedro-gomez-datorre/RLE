class FileManager:
    def read_file(self, path: str) -> str:
        try:
            with open(path, 'r') as f:
                content = f.read()

                if not content:
                    print(f"File is empty {path}")
              
            return content


        except FileNotFoundError:
            print("File not found error {path}")
            return
    
    def write_file(self, path: str, data: list) -> None:
        try:
            with open(path, 'w') as f:
                for item in data:
                    if isinstance(item, tuple):
                        char, count = item
                        f.write(f"{char}{count}")
                    else:
                        f.write(f"{char}")
    
        except FileNotFoundError:
            print("File not found error {path}")
            return
    
    def write_file_decode(self, path: str, data: str) -> None:
        try:
            with open(path, 'w') as f:
                f.write(data)
            
        except FileNotFoundError:
            print("File not found error {path}")
            return
