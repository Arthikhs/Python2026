class Father:

    def display(self):
        print("This is Father class")


class Son(Father):

    def display(self):
        super().display()
        print("This is Son class")


s = Son()
s.display()