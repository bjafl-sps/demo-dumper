import random

class Terning:
    def __init__(self, sider):
        self.sider = sider

    def kast(self):
        return random.randint(1, self.sider)



terning = Terning(6)
terning2 = Terning(20)

for _ in range(10):
    print(terning.kast(), terning2.kast(), sep=', ')


