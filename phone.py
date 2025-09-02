class smartphone:
    model="Galaxy S4"#attribute
#method 
def call(self):
    print(f'calling...')
#constructor
 def __init__(self, model, brand, number):
     self.model=model
     self.brand=brand
     self.number=number
     print(f"Smartphone Details:\n Model: {self.model}\n Brand: {self.brand}\n Number: {self.number}")
#inheritance
class feature_phone(smartphone):
    def __init__(self, model, brand, number, camera_quality):
        super().__init__(model, brand, number)
        self.camera_quality = camera_quality
        print(f"Feature Phone Details:\n Model: {self.model}\n Brand: {self.brand}\n Number: {self.number}\n Camera Quality: {self.camera_quality}")


#new polymorphism example
class Dog:
   def speak(self):
    return 'woof!'
class Cat:
   def speak(self):
    return 'meow!'
#polymorphism in action
for animal in [Dog(), Cat()]:
   print(animal.speak())