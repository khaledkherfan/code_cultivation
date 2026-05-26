class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.__name = name
        self.__height = height
        self.__age = age

    def get_name(self):
        return self.__name

    def set_name(self, name: str):
        self.__name = name

    def get_height(self):
        return self.__height

    def set_height(self, height: int):
        if height > 0:
            self.__height = height
            print("Height updated: " + str(height) + "cm [OK]")
        else:
            print(
                "\nInvalid operation attempted: height "
                + str(height) + "cm [REJECTED]"
            )
            print("Security: Negative height rejected\n")

    def get_age(self):
        return self.__age

    def set_age(self, age: int):
        if age > 0 and age <= 1000:
            self.__age = age
            print("Age updated: " + str(age) + " days [OK]")
        else:
            print("\nInvalid operation attempted: age "
                  + str(age) + " days [REJECTED]")
            print("Security: Negative Age rejected\n")

    def error_get_info(self):
        print(
            "Current Plant: "
            + self.__name
            + " ("
            + str(self.__height)
            + "cm, "
            + str(self.__age)
            + " days)\n"
        )


class flower(Plant):
    def __init__(self, name: str, height: int, age: int, color: str):
        super().__init__(name, height, age)
        self.__color = color

    def get_color(self):
        return self.__color

    def set_color(self, color: str):
        self.__clolr = color

    def display(self):
        print(
            self.get_name()
            + "(Flower): "
            + str(self.get_height())
            + "cm, "
            + str(self.get_age())
            + " days, "
            + self.get_color()
            + " color"
        )
        print(self.get_name() + " is blooming beautifully!\n")


class tree(Plant):
    def __init__(self, name: str, height: int, age: int, diameter: int):
        super().__init__(name, height, age)
        self.__diameter = diameter

    def get_diameter(self):
        return self.__diameter

    def set_color(self, diameter: int):
        self.__diameter = diameter

    def display(self):
        print(
            self.get_name()
            + "(Tree): "
            + str(self.get_height())
            + "cm, "
            + str(self.get_age())
            + " days, "
            + str(self.get_diameter())
            + "cm diameter"
        )
        print(self.get_name() + " provides 78 square meters of shade\n")


class vegetable(Plant):
    def __init__(self, name: str, height: int, age: int, harvest: str):
        super().__init__(name, height, age)
        self.__harvest = harvest

    def get_harvest(self):
        return self.__harvest

    def set_harvest(self, harvest: str):
        self.__harvest = harvest

    def display(self):
        print(
            self.get_name()
            + "(Vegetable): "
            + str(self.get_height())
            + "cm, "
            + str(self.get_age())
            + " days, "
            + self.get_harvest()
            + " harvest"
        )
        print(self.get_name() + " is rich in vitamin C\n")


def main():
    print("=== Garden Plant Types ===")
    f = flower("Rose", 25, 30, "red")
    f.display()
    o = tree("Oak", 500, 1825, 50)
    o.display()
    t = vegetable("Tomato", 80, 90, "summer")
    t.display()


if __name__ == "__main__":
    main()
