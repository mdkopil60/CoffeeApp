import tkinter as tk
from tkinter import messagebox

# Coffee prices
PRICES = {
    'Espresso': {'Small': 100, 'Medium': 120, 'Large': 140},
    'Latte': {'Small': 150, 'Medium': 240, 'Large': 260},
    'Cappuccino': {'Small': 130, 'Medium': 150, 'Large': 170}
}

# Main window
root = tk.Tk()
root.title("Coffee Order App")
root.geometry("350x500")
#root.resizable(False, False)
#root.configure(bg="white")

# Heading
tk.Label(root, text=" Coffee Order", font=("Arial", 18, 'bold')).pack(pady=10)

# Coffee type
tk.Label(root, text="Select Coffee Type:").pack()
coffee_var = tk.StringVar(value="Espresso")
for coffee in PRICES.keys():
    tk.Radiobutton(root, text=coffee, variable=coffee_var, value=coffee).pack(anchor='w')

# Size
tk.Label(root, text="\nSelect Size:").pack()
size_var = tk.StringVar(value="Small")
for size in ['Small', 'Medium', 'Large']:
    tk.Radiobutton(root, text=size, variable=size_var, value=size).pack(anchor='w')

# Quantity
tk.Label(root, text="\nEnter Quantity:").pack()
quantity_entry = tk.Entry(root)
quantity_entry.pack()

# Order function
def place_order():
    coffee = coffee_var.get()
    size = size_var.get()
    try:
        qty = int(quantity_entry.get())
        if qty <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid quantity!")
        return

    price = PRICES[coffee][size]
    total = price * qty
    msg = f"You ordered {qty} {size} {coffee}(s).\nTotal: ৳{total}"
    messagebox.showinfo("Order Placed", msg)

# Button
tk.Button(root, text="Place Order", command=place_order, bg="brown", fg="white", font=('Arial', 12, 'bold')).pack(pady=20)

# Run the app
root.mainloop()