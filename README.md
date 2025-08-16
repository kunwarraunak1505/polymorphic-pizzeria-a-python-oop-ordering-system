# Polymorphic Pizzeria: A Python OOP Ordering System

**Overview:**

This project demonstrates Object-Oriented Programming (OOP) principles in Python by creating a pizza ordering system.  The system allows for the creation of various pizza types (e.g., Margherita, Pepperoni, Vegetarian) through polymorphism, enabling flexible customization and order processing.  The design emphasizes clean code, modularity, and the effective use of OOP concepts such as inheritance, polymorphism, and encapsulation.

**How to Run:**

1. **Install Dependencies:** Ensure you have Python 3 installed.  Install the required packages listed in `requirements.txt` using pip:

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application:** Navigate to the project directory in your terminal and execute the main script:

   ```bash
   python main.py
   ```

**Example Output:**

The application will present an interactive menu allowing the user to select pizza types, add toppings, and specify quantities.  After placing the order, the system will display a summary of the order, including the pizza types, toppings, quantities, and the total cost.  An example output might look like this:


```
Welcome to Polymorphic Pizzeria!

Order Summary:
- Margherita Pizza (x1): $10.00
- Pepperoni Pizza (x2): $24.00
- Vegetarian Pizza (x1) with Mushrooms, Olives: $12.00

Total: $46.00

Thank you for your order!
```

**Project Structure:**

- `main.py`: The main application script.
- `pizza.py`: Contains the base Pizza class and subclasses for different pizza types.
- `order.py`: Handles order management and processing.
- `requirements.txt`: Lists project dependencies.


**Contributing:**

Contributions are welcome! Please feel free to open an issue or submit a pull request.


**License:**

[Specify your license here, e.g., MIT License]