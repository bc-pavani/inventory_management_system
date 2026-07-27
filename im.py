#New! Keyboard shortcuts … Drive keyboard shortcuts have been updated to give you first-letters navigation
import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import matplotlib.pyplot as plt

class InventoryManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Inventory Management System")

        # UI components
        self.label = tk.Label(root, text="Upload a CSV File with Inventory Data")
        self.label.pack(pady=10)

        self.upload_button = tk.Button(root, text="Browse File", command=self.browse_file)
        self.upload_button.pack(pady=5)

        self.view_button = tk.Button(root, text="View Inventory", command=self.view_inventory)
        self.view_button.pack(pady=5)

        self.low_stock_button = tk.Button(root, text="Show Low Stock", command=self.show_low_stock)
        self.low_stock_button.pack(pady=5)

        self.plot_stock_button = tk.Button(root, text="Plot Stock Levels", command=self.plot_stock_levels)
        self.plot_stock_button.pack(pady=5)

        self.filepath = None
        self.inventory_data = None

    def browse_file(self):
        # Open file dialog to select a CSV file
        self.filepath = filedialog.askopenfilename(
            title="Open CSV File",
            filetypes=[("CSV Files", "*.csv")]
        )
        if self.filepath:
            self.label.config(text=f"Selected File: {self.filepath}")

    def view_inventory(self):
        if not self.filepath:
            messagebox.showerror("Error", "Please select a file first!")
            return

        # Load CSV data using Pandas
        self.inventory_data = pd.read_csv(self.filepath)

        # Display the first 10 rows of the inventory
        inventory_text = self.inventory_data.head(10).to_string(index=False)
        messagebox.showinfo("Inventory Data", inventory_text)

    def show_low_stock(self):
        if self.inventory_data is None:
            messagebox.showerror("Error", "Please view the inventory first!")
            return

        # Filter low stock items (Quantity < 100)
        low_stock_data = self.inventory_data[self.inventory_data['Quantity'] < 100]

        # Display low stock items
        low_stock_text = low_stock_data.to_string(index=False)
        messagebox.showinfo("Low Stock Items", low_stock_text)

    def plot_stock_levels(self):
        if self.inventory_data is None:
            messagebox.showerror("Error", "Please view the inventory first!")
            return

        # Plot stock levels by category
        category_stock = self.inventory_data.groupby('Category')['Quantity'].sum()

        plt.figure(figsize=(10, 6))
        category_stock.plot(kind='bar', color='skyblue')
        plt.title("Stock Levels by Category")
        plt.xlabel("Category")
        plt.ylabel("Total Quantity")
        plt.tight_layout()
        plt.show()

# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryManagementApp(root)
    root.mainloop()
