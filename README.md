# ☕ Coffee Machine (ASCII Simulator)

A fun Python project that simulates a coffee machine right in your terminal, complete with ASCII art UI, animated brewing dots, and colorful output.

---

## ✨ Features
- Beautiful ASCII art coffee machine layout with buttons:
  - **ON / OFF**
  - **ESPRESSO / LATTE / CAPPUCCINO**
  - **REPORT**
- Animated brewing indicator (`☕ Brewing...`) with dynamic dots.
- Colorful terminal output using [`colorama`](https://pypi.org/project/colorama/).
- Beginner-friendly code with clean structure.

---

## 📂 Project Structure
```
coffee-machine/
│── coffee_machine.py   # Main program
│── requirements.txt    # Python dependencies
│── README.md           # Project documentation
```

---

## 🔧 Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/coffee-machine.git
   cd coffee-machine
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install colorama
   ```

---

## ▶️ Usage
Run the program with:
```bash
python coffee_machine.py
```

---

## 📺 Preview
```
 ________________________________________
|   _________________________________    |
|  |                                 |   |
|  |           COFFEE MACHINE        |   |
|  |_________________________________|   |
|   _____________     _______________    |
|  |             |   |               |   |
|  |     ON      |   |      OFF      |   |
|  |_____________|   |_______________|   |
|   ______________     ______________    |
|  |              |   |              |   |
|  |   ESPRESSO   |   |     LATTE    |   |
|  |______________|   |______________|   |
|   ________________     _____________   |
|  |                |   |             |  |
|  |   CAPPUCCINO   |   |    REPORT   |  |
|  |________________|   |_____________|  |
|                                        |
|        _______________                 |
|       |               |                |
|       |     CUP  ☕   |                |
|       |_______________|                |
|________________________________________|
```

---

## 🖥️ Example
When you press the **LATTE** button:
```
☕ Brewing... 
☕ Brewing... .
☕ Brewing... ..
☕ Brewing... ...
✅ Your Latte is ready! Enjoy ☕
```

When you press the **REPORT** button:
```
---- Coffee Machine Report ----
Water: 200ml
Milk: 150ml
Coffee: 50g
Cups: 5
-------------------------------
```

---

## 🚀 Future Improvements
- Add brewing sounds for Espresso, Latte, Cappuccino.
- Simulate ingredient usage & refill options.
- Create a menu system with keyboard input.
- Upgrade ASCII art with more detail.

---

## 🤝 Contributing
Pull requests and improvements are welcome!  
If you have new ASCII designs or fun features, feel free to open an issue or PR.

---

## 📜 License
This project is open-source and available under the **MIT License**.

---

Made with ❤️ and ☕ by [Chinmay](https://github.com/Chinmay18-c)
