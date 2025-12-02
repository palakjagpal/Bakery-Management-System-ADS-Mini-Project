# 🍞 FreshBakes – Bakery Management System (Python CLI Project)

A Python mini project that simulates a bakery management system with separate roles for **Customer** and **Owner**.  
This project demonstrates data structures, order processing, inventory control, payment handling, and a clean CLI interface.

---

## 🚀 Features

### 👤 **Customer Panel**
- View bakery menu  
- Add items to cart (by ID or name)  
- View cart & total amount  
- Remove last added item (Undo function using a Stack)  
- Checkout  
- Choose payment mode (Cash / Card / UPI)  
- Automatic order timestamp  
- Order stored as **PENDING** until Owner confirms  
- View **Last Order Summary** anytime  

---

### 🛠️ **Owner Panel**
- View full bakery menu with stock  
- Add new bakery items  
- Update existing items  
- Remove an item from inventory  
- Confirm or Reject pending payments (using Queue / Deque)  
- Deduct stock automatically on confirmation  
- View all finalized orders  
- View registered customers  

---

## 📦 Data Structures Used

| Concept | Usage |
|--------|--------|
| **Dictionary** | Menu inventory (ID → Item details) |
| **List** | Cart items, Undo stack, Customer list |
| **Deque** | Pending payments and Confirmed orders |
| **Functions** | Modular code to separate responsibilities |
| **Exception Handling** | Input validation throughout the program |

---

## 📁 Project Structure
```
Bakery-Management/
│── bakery.py        # Main program file
│── README.md        # Documentation
```

---

## ▶️ How to Run

1. Install Python 3.10+  
2. Run the script:
```bash
python bakery.py
```
3. Select your role:
```
1. Customer
2. Owner
3. Exit
```

---

## 🧪 Sample Functionalities

### Customer Checkout Flow:
- Adds items
- Confirms payment
- Moves order to **pending queue**
- Owner confirms later  
- Status changes to: PENDING → CONFIRMED → COMPLETED

### Owner Confirmation Flow:
- Views all pending payments
- Confirms or rejects each one
- Deducts inventory stock upon confirmation

---

## 🎯 Learning Objectives
This project helps practice:
- Python data structures (list, dict, deque)
- Stack & Queue operations
- Real-time data updates
- CLI menu navigation
- Exception handling
- Basic OOP concepts without classes
- Modular programming

---

## 📜 Acknowledgements
This project is developed as part of a Python mini-project for learning data structures and logical program design.

---

## 📧 Contact
For queries or suggestions, feel free to reach out!

---

Happy Baking! 🥐🍰  
“Freshly Baked Happiness – Delivered with Python.”
