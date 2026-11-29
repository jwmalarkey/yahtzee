from random import randint


class Die:

    def __init__(self):
        self.value = None
        self.held = False

    def hold(self) -> bool:
        self.held = not self.held
        return self.held

    def roll(self):
        if not self.held:
            self.value = randint(1, 6)


def get_dice() -> list[Die]:
    return [Die() for _ in range(5)]
