class person:
    def __init__(self,name,idnum):
        self.name=name
        self.idnum=idnum
    def display(self):
        print(self.name)
        print(self.idnum)
class employee(person):
    def __init__(self, name, idnum,salary,post):
        self.salary=salary
        self.post=post
        super().__init__(name, idnum)
a=employee("bob",203722,30000,"manager")
a.display()