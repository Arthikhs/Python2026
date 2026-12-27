class gradenfather():
    def tall(self):
        print("tall")
class father(gradenfather):
    def  white(self):
        print("white")
class son(father):
    def fat(self):
        print("fat")
a = son()
a.gradenfather()
a.father()
a.son()                        

