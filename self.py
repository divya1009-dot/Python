class vechicle:
    def __init__(self, max_speed, Milage):
        self.max_speed=max_speed
        self.Milage=Milage
modele=vechicle(250, 300)
print('the max speed is',modele.max_speed)
print('the milage is',modele.Milage)