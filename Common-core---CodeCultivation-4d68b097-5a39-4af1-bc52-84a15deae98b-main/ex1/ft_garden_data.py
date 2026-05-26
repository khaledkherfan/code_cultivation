class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def display(self):
        print(self.name, ": ", self.height, "cm, ", self.age, "days old")


def main():
    print("=== Garden Plant Registry ===")
    plants = ["Rose", "Sunflower", "Cactus"]
    height = [25, 80, 15]
    age = [30, 45, 120]
    i = 0
    while i in range(3):
        p = Plant(plants[i], height[i], age[i])
        p.display()
        i += 1


if __name__ == "__main__":
    main()
