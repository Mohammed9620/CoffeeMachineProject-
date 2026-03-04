# CoffeeMachineProject-
A Python command-line application that simulates a digital coffee machine
# Coffee Machine Project ☕

A Python-based command-line application that simulates a digital coffee machine. This project demonstrates foundational programming concepts such as while-loops, functions, resource management, and state handling.

# Features

* **Three Drink Options:** Choose between Espresso, Latte, and Cappuccino.
* **Resource Management:** The machine checks if there are enough ingredients (water, milk, coffee) before processing an order.
* **Payment Processing:** Accepts coins, calculates total value, and returns exact change if the user overpays. Prompts for more money if the amount is insufficient.
* **Inventory Report:** Type `report` to view current levels of water, milk, coffee, and total money collected.
* **Refill System:** Type `refill` to easily restock the machine's ingredients.
* **Power Off:** Type `off` to safely shut down the machine.

# Built With

* Python 3.x

# Project Structure

* `main.py`: Contains the main logic and application loop.
* `data.py`: A separate file containing the `MENU` dictionary (drink prices and ingredients) and initial `resources`.

## 💻 How to Run

1. Clone this repository.
2. Ensure you have both `main.py` and `data.py` in the same directory.
3. Run the script in your terminal:
   ```bash
   python main.py
