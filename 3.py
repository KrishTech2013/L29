class bird:
    def __init__ (self):
        print("Bird is ready")
    def whoisthis(self):
        print("bird")
    def swim(self):
        print("swim faster")
class Penguin:
    def __init__(self):
        super().__init__()
        print("Penguin is ready")
    def whoisthis(self):
        print("penguin")
    def run(self):
        print("run faster")

peggy = Penguin()
peggy.whoisthis()
peggy.run()
peggy.run()