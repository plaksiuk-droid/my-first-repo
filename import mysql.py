import mysql.connector
from tkinter import *
from tkinter import messagebox, ttk

# --- БЛОК РОБОТИ З БД ---
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="library_db"
    )

def fetch_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    conn.close()
    return rows

# --- БЛОК GUI (Tkinter) ---
class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Управління Бібліотекою (CRUD)")
        self.root.geometry("800x500")

        # Змінні для полів введення
        self.title_var = StringVar()
        self.author_var = StringVar()
        self.year_var = StringVar()
        self.qty_var = StringVar()

        # 1. Форма введення (Ліва частина)
        EntryFrame = Frame(self.root, bd=2, relief=RIDGE, padx=10, pady=10)
        EntryFrame.place(x=10, y=10, width=300, height=480)

        Label(EntryFrame, text="Назва:").grid(row=0, column=0, sticky=W)
        Entry(EntryFrame, textvariable=self.title_var).grid(row=0, column=1, pady=5)

        Label(EntryFrame, text="Автор:").grid(row=1, column=0, sticky=W)
        Entry(EntryFrame, textvariable=self.author_var).grid(row=1, column=1, pady=5)

        Label(EntryFrame, text="Рік:").grid(row=2, column=0, sticky=W)
        Entry(EntryFrame, textvariable=self.year_var).grid(row=2, column=1, pady=5)

        Label(EntryFrame, text="К-сть:").grid(row=3, column=0, sticky=W)
        Entry(EntryFrame, textvariable=self.qty_var).grid(row=3, column=1, pady=5)

        # Кнопки CRUD
        Button(EntryFrame, text="Додати", command=self.add_book, bg="green", fg="white", width=10).grid(row=4, column=0, pady=10)
        Button(EntryFrame, text="Видалити", command=self.delete_book, bg="red", fg="white", width=10).grid(row=4, column=1, pady=10)
        Button(EntryFrame, text="Оновити", command=self.update_book, bg="blue", fg="white", width=10).grid(row=5, column=0)

        # 2. Таблиця (Права частина)
        TableFrame = Frame(self.root, bd=2, relief=RIDGE)
        TableFrame.place(x=320, y=10, width=470, height=480)

        self.tree = ttk.Treeview(TableFrame, columns=("id", "title", "author", "year", "qty"), show='headings')
        self.tree.heading("id", text="ID")
        self.tree.heading("title", text="Назва")
        self.tree.heading("author", text="Автор")
        self.tree.heading("qty", text="К-сть")
        self.tree.column("id", width=30)
        self.tree.pack(fill=BOTH, expand=1)
        
        self.refresh_table()

    def refresh_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for row in fetch_data():
            self.tree.insert('', END, values=row)

    def add_book(self):
        if self.title_var.get() == "":
            messagebox.showerror("Помилка", "Введіть назву книги!")
            return
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO books (title, author, year, quantity) VALUES (%s, %s, %s, %s)",
                       (self.title_var.get(), self.author_var.get(), self.year_var.get(), self.qty_var.get()))
        conn.commit()
        conn.close()
        self.refresh_table()
        messagebox.showinfo("Успіх", "Запис додано!")

    def delete_book(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Увага", "Виберіть книгу!")
            return
        book_id = self.tree.item(selected_item)['values'][0]
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM books WHERE id=%s", (book_id,))
        conn.commit()
        conn.close()
        self.refresh_table()

    def update_book(self):
        # Аналогічна логіка SQL UPDATE з використанням UPDATE books SET ... WHERE id = ...
        pass

if __name__ == "__main__":
    root = Tk()
    app = LibraryApp(root)
    root.mainloop()