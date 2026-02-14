class fruit:
    taste = "sweet"

    def __init__(self, name, color):
        self.name = name
        self.color = color

apple = fruit("Apple", "Red")
mango = fruit("Mango", "Green")


print(mango.color)
print(apple.name)
print(mango.name,"is a ",mango.taste,"fruit and is",mango.color,"in color")