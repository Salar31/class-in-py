class Computer:
    def __init__(self,cpu,ram):

        self.cpu = cpu
        self.ram = ram




    def comfig(self):
        print("comfig is", {self.cpu}, {self.ram})    





com1 = Computer('i5',16)
com2 = Computer('i7',32)
com1.comfig()
com2.comfig()