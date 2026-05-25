
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
from tkinter import simpledialog
import os
from datetime import datetime


LOG_FILE = "script18.log"


class SearchApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Поиск строк")
        self.root.geometry("900x500")

        # =========================
        # MENU
        # =========================

        menubar = tk.Menu(root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Открыть...", command=self.open_file)

        menubar.add_cascade(label="Файл", menu=file_menu)

        log_menu = tk.Menu(menubar, tearoff=0)
        log_menu.add_command(label="Экспорт...", command=self.export_results)
        log_menu.add_command(label="Добавить в лог", command=self.add_to_log)
        log_menu.add_command(label="Просмотр", command=self.view_log)

        menubar.add_cascade(label="Лог", menu=log_menu)

        root.config(menu=menubar)

        # =========================
        # LISTBOX
        # =========================

        self.listbox = tk.Listbox(root, font=("Consolas", 11))

        scrollbar = tk.Scrollbar(root)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox.pack(fill=tk.BOTH, expand=True)

        self.listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.listbox.yview)

        # =========================
        # STATUS BAR
        # =========================

        self.status_frame = tk.Frame(root)
        self.status_frame.pack(fill=tk.X, side=tk.BOTTOM)

        self.status_left = tk.Label(
            self.status_frame,
            text="Готово",
            anchor="w",
            relief=tk.SUNKEN
        )

        self.status_left.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.status_right = tk.Label(
            self.status_frame,
            text="0 байт",
            width=25,
            anchor="w",
            relief=tk.SUNKEN
        )

        self.status_right.pack(side=tk.RIGHT)

        # =========================
        # LOG CHECK
        # =========================

        if not os.path.exists(LOG_FILE):
            messagebox.showinfo(
                "Информация",
                "Файл лога не найден. Файл будет создан автоматически"
            )

            open(LOG_FILE, "w", encoding="utf-8").close()

    # =========================
    # SEARCH
    # =========================

    def open_file(self):

        filepath = filedialog.askopenfilename(
            title="Открыть файл"
        )

        if not filepath:
            return

        pattern = simpledialog.askstring(
            "Шаблон",
            "Введите строку для поиска:"
        )

        if not pattern:
            return

        try:

            with open(filepath, "r", encoding="utf-8") as file:

                lines = file.readlines()

                for number, line in enumerate(lines, start=1):

                    if pattern.lower() in line.lower():

                        current_time = datetime.now().strftime(
                            "%d.%m.%Y %H:%M:%S"
                        )

                        result = (
                            f"[{current_time}] "
                            f"Строка {number}: "
                            f"{line.strip()}"
                        )

                        self.listbox.insert(tk.END, result)

            # статус
            self.status_left.config(
                text=f"Обработан файл {filepath}"
            )

            size = os.path.getsize(filepath)

            formatted_size = f"{size:,}".replace(",", " ")

            self.status_right.config(
                text=f"{formatted_size} байт"
            )

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    # =========================
    # EXPORT
    # =========================

    def export_results(self):

        filepath = filedialog.asksaveasfilename(
            title="Сохранить файл",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")]
        )

        if not filepath:
            return

        try:

            with open(filepath, "w", encoding="utf-8") as file:

                for item in self.listbox.get(0, tk.END):
                    file.write(item + "\n")

            messagebox.showinfo(
                "Успех",
                "Данные экспортированы"
            )

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    # =========================
    # ADD TO LOG
    # =========================

    def add_to_log(self):

        try:

            with open(LOG_FILE, "a", encoding="utf-8") as file:

                for item in self.listbox.get(0, tk.END):
                    file.write(item + "\n")

            messagebox.showinfo(
                "Успех",
                "Данные добавлены в лог"
            )

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    # =========================
    # VIEW LOG
    # =========================

    def view_log(self):

        answer = messagebox.askyesno(
            "Подтверждение",
            "Вы действительно хотите открыть лог?\n"
            "Данные последних поисков будут потеряны!"
        )

        if not answer:
            return

        try:

            self.listbox.delete(0, tk.END)

            with open(LOG_FILE, "r", encoding="utf-8") as file:

                for line in file:
                    self.listbox.insert(tk.END, line.strip())

            self.status_left.config(text="Открыт лог")

            size = os.path.getsize(LOG_FILE)

            formatted_size = f"{size:,}".replace(",", " ")

            self.status_right.config(
                text=f"{formatted_size} байт"
            )

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))


# =========================
# START
# =========================

root = tk.Tk()

app = SearchApp(root)

root.mainloop()
