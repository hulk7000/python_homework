class Item:
    def __init__(self, name, amount, rarity):
        self.name = name
        self.amount = amount
        self.rarity = rarity

    def show(self):
        print(f"{self.name} x{self.amount} [{self.rarity}]")

class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_inventory(self):
        print("\nINVENTORY")
        for item in self.items:
            item.show()

bag = Inventory()

add_items = [
    bag.add_item(Item("Iron Sword", 1, "Common")),
    bag.add_item(Item("Health Potion", 3, "Rare")),
    bag.add_item(Item("Gold Coin", 50, "Common")),
    bag.add_item(Item("Magic Staff", 1, "Epic")),
    bag.add_item(Item("Apple", 5, "Common"))
]

bag.show_inventory()


# class Pay:
#     def __init__(self, name, pay_amount, work_type):
#         self.name = name
#         self.pay_amount = pay_amount
#         self.work_type = work_type
#
#     def show(self):
#         print("Name:", self.name)
#         print("Pay:", self.pay_amount)
#         print("Work:", self.work_type)
#         print()
#
# worker1 = Pay("Hulk", 1000, "Research")
# worker2 = Pay("Frank", 2500, "Engineering")
# worker3 = Pay("Lily", 800, "Delivery")
# worker4 = Pay("Bruce", 1500, "Security")
#
# workers = [
#     worker1,
#     worker2,
#     worker3,
#     worker4
# ]
#
# for worker in workers:
#     worker.show()