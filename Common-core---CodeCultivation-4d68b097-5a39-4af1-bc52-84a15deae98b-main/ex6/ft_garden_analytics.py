class Plant:
    def __init__(self, name: str, height: int):
        self.name = name
        self.height = height

    def grow(self):
        self.height += 1
        print(self.name + " grew 1cm")

    def __str__(self):
        return f"{self.name} :{self.height}cm"


class FloweringPlant(Plant):
    """Class that produces flowers"""

    def __init__(self, name: str, height: int, color: str):
        super().__init__(name, height)
        self.color = color
        self.blooming = True

    def __str__(self):
        if self.blooming:
            bloom_status = "blooming"
        else:
            bloom_status = "not blooming"
        return (
            f"{self.name}: {self.height}cm, "
            f"{self.color} flowers ({bloom_status})"
        )


class PrizeFlower(FloweringPlant):
    """Type of flower with prize points"""

    def __init__(self, name: str, height: int, color: str, prize_point: int):
        super().__init__(name, height, color)
        self.prize_point = prize_point

    def __str__(self):
        if self.blooming:
            bloom_status = "blooming"
        else:
            bloom_status = "not blooming"
        return (
            f"{self.name}: {self.height}cm, {self.color} flowers "
            f"({bloom_status}), Prize points: {self.prize_point}"
        )


class GardenManager:
    """Manages multiple gardens with analytics capabilities"""

    total_gardens = 0

    def __init__(self, name):
        self.name = name
        self.plants = []
        self.status = GardenStatus()
        GardenManager.total_gardens += 1

    def add_plant(self, plant):
        self.plants.append(plant)
        self.status.record_plant_added()
        print(f"Added {plant.name} to {self.name}'s garden")

    def grow_all(self):
        print(f"{self.name} is helping all plants grow...")
        for plant in self.plants:
            plant.grow()
            self.status.record_growth()

    def get_garden_score(self):
        score = 0
        for plant in self.plants:
            score += plant.height
            if isinstance(plant, PrizeFlower):
                score += plant.prize_point
        return score

    def generate_report(self):
        print(f"\n=== {self.name}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            print(f"- {plant}")
        print(self.status.get_report())

        regular = 0
        flowering = 0
        prize = 0

        for plant in self.plants:
            if isinstance(plant, PrizeFlower):
                prize += 1
            elif isinstance(plant, FloweringPlant):
                flowering += 1
            else:
                regular += 1

        print(
            f"Plant types: {regular} regular, "
            f"{flowering} flowering, {prize} prize flowers"
        )

    @classmethod
    def create_garden_network(cls, owners):
        gardens = []
        for owner in owners:
            gardens.append(cls(owner))
        return gardens

    @staticmethod
    def validate_height(height):
        return 0 < height < 1000


class GardenStatus:
    def __init__(self):
        self.plants_added = 0
        self.total_growth = 0

    def record_plant_added(self):
        self.plants_added += 1

    def record_growth(self):
        self.total_growth += 1

    def get_report(self):
        return (
            f"Plant added: {self.plants_added}, "
            f"Total growth: {self.total_growth}cm"
        )


def main():
    print("=== Garden Management System Demo ===\n")

    alice_garden = GardenManager("Alice")

    oak = Plant("Oak Tree", 100)
    rose = FloweringPlant("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)

    alice_garden.add_plant(oak)
    alice_garden.add_plant(rose)
    alice_garden.add_plant(sunflower)

    print()
    alice_garden.grow_all()
    alice_garden.generate_report()

    print(
        f"\nHeight validation test: "
        f"{GardenManager.validate_height(150)}"
    )

    bob_garden = GardenManager("Bob")
    tulip = FloweringPlant("Tulip", 30, "pink")
    cactus = Plant("Cactus", 60)

    bob_garden.add_plant(tulip)
    bob_garden.add_plant(cactus)

    print(
        f"\nGarden scores - Alice: {alice_garden.get_garden_score()}, "
        f"Bob: {bob_garden.get_garden_score()}"
    )

    print(f"Total gardens managed: {GardenManager.total_gardens}")


if __name__ == "__main__":
    main()
