class father:
    def gardening(self):
        print("gr")

class mother:
    def cooking(self):
        print("cook")

class child(father,mother):
    def play(self):
        print("plsy")    

c = child()

c.gardening()
c.cooking()
c.play()                  