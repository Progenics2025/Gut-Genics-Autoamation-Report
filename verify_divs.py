
import html.parser
def check_div_balance(filename):
    with open(filename, 'r') as f:
        content = f.read()
    
    class DivParser(html.parser.HTMLParser):
        def __init__(self):
            super().__init__()
            self.stack = []
            self.extra_closing = []
        def handle_starttag(self, tag, attrs):
            if tag == 'div':
                self.stack.append(self.getpos())
        def handle_endtag(self, tag):
            if tag == 'div':
                if not self.stack:
                    self.extra_closing.append(self.getpos())
                else:
                    self.stack.pop()

    parser = DivParser()
    parser.feed(content)
    
    if parser.extra_closing:
        for pos in parser.extra_closing:
            print(f"Extra closing div at line {pos[0]}")
    
    if parser.stack:
        for pos in parser.stack:
            print(f"Unclosed div at line {pos[0]}")
    
    if not parser.extra_closing and not parser.stack:
        print("All divs balanced correctly.")

if __name__ == "__main__":
    check_div_balance("/home/progenics-bioinfo/GUT Genics Report Automation/gut_genics_report_New Design_V2.html")
