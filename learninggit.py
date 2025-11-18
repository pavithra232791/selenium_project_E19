class Modulus:
    def Mod(self,start,end):
        for i in range(start,end):
            if i%2==0:
                print("even")
            else:
                print("odd")
num=Modulus()
num.Mod(10,100)