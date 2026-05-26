class Plant:
    total = 0

    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age
        Plant.total += 1
        print(
            "Created: "
            + self.name
            + " ("
            + str(self.height)
            + "cm, "
            + str(self.age)
            + "days)"
        )


def main():
    print("=== Plant Factory Output ===")

    plants = ["Rose", "Oak", "Cactus", "Sunflower", "Fern"]
    heights = [25, 200, 5, 80, 15]
    ages = [30, 365, 90, 45, 120]
    i = 0
    while i in range(len(plants)):
        p = Plant(plants[i], heights[i], ages[i])
        i += 1
    print("\nTotal plants created: ", p.total)


if __name__ == "__main__":
    main()
