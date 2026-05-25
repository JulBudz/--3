import tkinter as tk
from tkinter import ttk


class StringFormatter:

    @staticmethod
    def remove_short_words(text, min_length):
        words = text.split()
        result = []

        for word in words:
            if len(word) >= min_length:
                result.append(word)

        return " ".join(result)

    @staticmethod
    def replace_digits(text):
        result = ""

        for ch in text:
            if ch.isdigit():
                result += "*"
            else:
                result += ch

        return result

    @staticmethod
    def add_spaces(text):
        return " ".join(text)

    @staticmethod
    def sort_by_length(text):
        words = text.split()
        words.sort(key=len)

        return " ".join(words)

    @staticmethod
    def sort_lexicographically(text):
        words = text.split()
        words.sort()

        return " ".join(words)


def format_text():

    text = entry_input.get()

    # 1. Удаление коротких слов
    if remove_var.get():
        min_len = spin_value.get()
        text = formatter.remove_short_words(text, min_len)

    # 2. Замена цифр
    if digits_var.get():
        text = formatter.replace_digits(text)

    # 3. Вставка пробелов
    if spaces_var.get():
        text = formatter.add_spaces(text)

    # 4. Сортировка
    if sort_var.get():

        # сортировка по размеру
        if sort_type.get() == 1:
            text = formatter.sort_by_length(text)

        # лексикографическая сортировка
        elif sort_type.get() == 2:
            text = formatter.sort_lexicographically(text)

    result_var.set(text)


formatter = StringFormatter()

window = tk.Tk()
window.title("StringFormatter Demo")
window.geometry("520x320")
window.resizable(False, False)

main_frame = ttk.Frame(window, padding=10)
main_frame.pack(fill="both", expand=True)

# =========================
# Строка
# =========================

label_input = ttk.Label(main_frame, text="Строка:")
label_input.grid(row=0, column=0, sticky="w", pady=5)

entry_input = ttk.Entry(main_frame, width=50)
entry_input.grid(row=0, column=1, columnspan=4, pady=5)

entry_input.insert(0, "your password abcdef12345 is not safe")

# =========================
# Чекбоксы
# =========================

remove_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
spaces_var = tk.BooleanVar(value=True)
sort_var = tk.BooleanVar(value=True)

check_remove = ttk.Checkbutton(
    main_frame,
    text="Удалить слова размером меньше",
    variable=remove_var
)
check_remove.grid(row=1, column=1, sticky="w", pady=5)

spin_value = tk.IntVar(value=5)

spinbox = ttk.Spinbox(
    main_frame,
    from_=1,
    to=20,
    width=5,
    textvariable=spin_value
)
spinbox.grid(row=1, column=2)

label_letters = ttk.Label(main_frame, text="букв")
label_letters.grid(row=1, column=3, sticky="w")

check_digits = ttk.Checkbutton(
    main_frame,
    text="Заменить все цифры на *",
    variable=digits_var
)
check_digits.grid(row=2, column=1, sticky="w", pady=5)

check_spaces = ttk.Checkbutton(
    main_frame,
    text="Вставить по пробелу между символами",
    variable=spaces_var
)
check_spaces.grid(row=3, column=1, sticky="w", pady=5)

check_sort = ttk.Checkbutton(
    main_frame,
    text="Сортировать слова в строке",
    variable=sort_var
)
check_sort.grid(row=4, column=1, sticky="w", pady=5)

# =========================
# RadioButton
# =========================

sort_type = tk.IntVar(value=2)

radio_length = ttk.Radiobutton(
    main_frame,
    text="По размеру",
    variable=sort_type,
    value=1
)
radio_length.grid(row=5, column=1, sticky="w", padx=30)

radio_lexic = ttk.Radiobutton(
    main_frame,
    text="Лексикографически",
    variable=sort_type,
    value=2
)
radio_lexic.grid(row=6, column=1, sticky="w", padx=30)

# =========================
# Кнопка
# =========================

button_format = ttk.Button(
    main_frame,
    text="Форматировать",
    command=format_text
)
button_format.grid(
    row=7,
    column=1,
    columnspan=3,
    sticky="ew",
    pady=15
)

# =========================
# Результат
# =========================

label_result = ttk.Label(main_frame, text="Результат:")
label_result.grid(row=8, column=0, sticky="w")

result_var = tk.StringVar()

entry_result = ttk.Entry(
    main_frame,
    width=50,
    textvariable=result_var
)
entry_result.grid(row=8, column=1, columnspan=4, pady=5)

window.mainloop()