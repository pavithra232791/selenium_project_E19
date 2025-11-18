class Modulus:
    def Mod(self,start,end):
        for i in range(start,end):
            if 10%2==0:
                print("even")
            else:
                print("odd")
num=Modulus()
Mod(10,100)