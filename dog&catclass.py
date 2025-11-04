class animal:
    def sound(self):
        print("Animal Generic Sound")
class dog(animal):
    def sound(self):
        print("Dog sounds lke:- Bow Bow")
class cat(animal):
    def sound(self):
        print("cat sounds like:- Meow,meow")


d=dog()
c=cat()

d.sound()
c.sound()
