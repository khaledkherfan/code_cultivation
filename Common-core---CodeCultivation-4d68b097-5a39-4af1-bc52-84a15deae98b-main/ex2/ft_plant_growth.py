class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def plant_grow(self):
        self.height += 1

    def plant_age(self):
        self.age += 1

    def get_info(self):
        print(self.name, ": ", self.height, "cm, ", self.age, "days old")


def main():
    p = Plant("Rose", 25, 30)
    print("=== Day 1 ===")
    p.get_info()
    intial_hi = p.height
    i = 1
    while i in range(7):
        p.plant_grow()
        p.plant_age()
        i += 1
    print("=== Day 7 ===")
    p.get_info()
    print("Growth this week: +" + str(p.height - intial_hi) + "cm")


if __name__ == "__main__":
    main()
