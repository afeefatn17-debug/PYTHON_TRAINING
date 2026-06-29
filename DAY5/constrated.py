#default constructor
class student:
    batch=4
    def __init__(self,name):
        self.name=name
        print(self.name)
s1=student("chessa")