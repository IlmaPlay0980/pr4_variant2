class Goods:
    def __init__(self, name, country, price):
        self.name = name
        self.country = country
        self.price = price
        self.discount = 0

    def add_discount(self, percent):
        if 0 <= percent <= 100:
            self.discount = percent

    def final_price(self):
        return self.price - (self.price * self.discount / 100)


class Auto(Goods):
    count = 0

    def __init__(self, name, country, price):
        super().__init__(name, country, price)
        self.engine_volume = 0
        Auto.count += 1

    def add_engine_volume(self, volume):
        if volume > 0:
            self.engine_volume = volume

    def __str__(self):
        return f"Auto: {self.name}, {self.country}, {self.final_price()} грн, об'єм: {self.engine_volume} л"


class Jewelry(Goods):
    count = 0

    def __init__(self, name, country, price):
        super().__init__(name, country, price)
        self.material = ""
        Jewelry.count += 1

    def add_material(self, material):
        if material in ["срібло", "золото", "платина"]:
            self.material = material

    def __str__(self):
        return f"Jewelry: {self.name}, {self.country}, {self.final_price()} грн, матеріал: {self.material}"


# === Головна частина ===
items = []

while True:
    choice = input("Додати Auto (A) або Jewelry (J), або Q для виходу: ").upper()
    if choice == "Q":
        break

    name = input("Назва: ")
    country = input("Країна: ")
    price = float(input("Ціна: "))

    if choice == "A":
        obj = Auto(name, country, price)
        volume = float(input("Об'єм двигуна (л): "))
        obj.add_engine_volume(volume)
    else:
        obj = Jewelry(name, country, price)
        material = input("Матеріал (срібло/золото/платина): ")
        obj.add_material(material)

    discount = float(input("Знижка (%): "))
    obj.add_discount(discount)

    items.append(obj)
    print("✅ Товар додано!\n")

print("\n=== Список товарів ===")
for i in items:
    print(i)

print("\n=== Підсумок ===")
print("Кількість автомобілів:", Auto.count)
print("Кількість ювелірних виробів:", Jewelry.count)
