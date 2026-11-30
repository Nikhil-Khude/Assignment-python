class printer:
    def print_data(self):
        print("Printing document")

class scanner:
    def scan_data(self):
        print("Scanning document")

class machine:
    def __init__(self):
        self.printer=printer()
        self.scanner=scanner()

    def method(self):
        self.printer.print_data()
        self.scanner.scan_data()

obj=machine()
obj.method()