class DogBreed:
    def __init__(self, name, size, breed, colour, disabilities, weight):
        self.name = name
        self.size = size
        self.disabilities = disabilities
        self.breed = breed
        self.colour = colour
        self.weight = weight
dog1 = DogBreed("Snowy", "medium", "Labrador", "golden", "no disabilities", 30)
def display_info(dog):
    return f"{dog.name} is a {dog.size} dog that weighs {dog.weight} lbs and is {dog.colour} in color and has {dog.disabilities}."
print(display_info(dog1))