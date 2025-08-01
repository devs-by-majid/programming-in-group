class Logger:
    def __init__(self, file_name):
        self.file_name = open(file_name, "r+")
        
    def write_log(self, write):
        self.file_name.write(write)
        
    def __del__(self):
        self.file_name.close()
        print("Log file close\ndeletion")
        
        
file = Logger("file.txt")
print("----")
file.write_log("hi")
