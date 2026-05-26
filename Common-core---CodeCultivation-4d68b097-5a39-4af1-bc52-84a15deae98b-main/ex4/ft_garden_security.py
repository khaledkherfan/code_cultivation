class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.__name = name
        self.__height = height
        self.__age = age
        print("Plant Created: " + self.get_name())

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
            print(
                "\nInvalid operation attempted: age "
                + str(age) + " days [REJECTED]"
                )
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


def main():
    print("=== Garden Security System ===")
    p = Plant("Rose", 20, 25)
    p.set_height(25)
    p.set_age(30)
    p.set_height(-23)
    # p.set_age(-12)
    p.error_get_info()


if __name__ == "__main__":
    main()
