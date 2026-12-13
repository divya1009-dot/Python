class parrot:
    species='bird'
    def __init__ (self, name, age):
        self.name=name
        self.age=age
parry=parrot('parry', 9)
tom=parrot('tom', 13)
print(f'parry is a {parry.species}')
print(f'tom is a {tom.species}')
print(f"{parry.name} is {parry.age} years old")
print(f'{tom.name} is {tom. age} years old')