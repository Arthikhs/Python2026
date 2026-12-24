class Father:
    def property(self):
        print("Father's property")

class Son(Father):
    def property(self):
        print("Son's property")

s = Son()
s.property()