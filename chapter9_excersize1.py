class Restaurant:

    def __init__(self, name, type):

        self.name = name
        self.type = type

    def describe_restaurant(self):
        print(f'The restaurant name is {self.name}')
        print(f'The restaurant sells {self.type}')

    def open_restaurant(self):

        print(f'{self.name} is open')


restaurant = Restaurant('Coopers', 'Soul Food')

print(f'{restaurant.name}')
print(f'{restaurant.type}')
restaurant.describe_restaurant()
restaurant.open_restaurant()
