import datetime

class Pizza:
    def __init__(self, size, toppings):
        self.size = size
        self.toppings = toppings
        self.price = self._calculate_price()

    def _calculate_price(self):
        price = 10  # Base price
        price += len(self.toppings) * 1.5  # Topping cost
        if self.size == "large":
            price += 3
        return price

    def __str__(self):
        return f"{self.size.capitalize()} pizza with {', '.join(self.toppings)} - ${self.price:.2f}"


class Order:
    def __init__(self, pizzas, customer_name, order_time=None):
        self.pizzas = pizzas
        self.customer_name = customer_name
        self.order_time = order_time or datetime.datetime.now()
        self.total_price = self._calculate_total()

    def _calculate_total(self):
        return sum(pizza.price for pizza in self.pizzas)

    def __str__(self):
        pizza_list = "\n".join(str(pizza) for pizza in self.pizzas)
        return f"Order for {self.customer_name} placed at {self.order_time.strftime('%Y-%m-%d %H:%M:%S')}\n{pizza_list}\nTotal: ${self.total_price:.2f}"


# Sample order data
pizza1 = Pizza("large", ["pepperoni", "mushrooms"])
pizza2 = Pizza("medium", ["cheese"])
pizza3 = Pizza("small", ["olives", "onions", "peppers"])

order1 = Order([pizza1, pizza2], "Alice")
order2 = Order([pizza3], "Bob")

# Print the orders
print(order1)
print("\n")
print(order2)