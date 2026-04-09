# --- Импортирование зависимостей ---
import random
import string
import tkinter as tk
from tkinter import messagebox


# --- Логика генерации пароля ---
def generate_password() -> None:
    try:
        length = int(length_entry.get())
        if length < 8:
            messagebox.showwarning("Внимание (Недопустимое значение)", "Длина сгенерированного пароля не может быть меньше 8 символов.")
        elif length > 32:
            messagebox.showwarning("Внимание (Недопустимое значение)", "Длина сгенерированного пароля не может превышать 32 символа.")
        # Определяем наборы символов
        lower = string.ascii_lowercase
        upper = string.ascii_uppercase
        digits = string.digits
        symbols = string.punctuation

        # Объединяем все символы
        all_chars = lower + upper + digits + symbols

        # Генерация пароля
        # Используем random.choices для возможности повторения символов
        password = ''.join(random.choices(all_chars, k=length))

        # Показываем результат в поле ввода
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)
        # Запускаем проверку сложности для сгенерированного пароля
        check_strength()
    except ValueError:
        messagebox.showerror("Ошибка (Некорректный ввод)", "Введите корректное число (длину пароля).")


# --- Логика проверки сложности ---
def check_strength() -> None:
    password = password_entry.get()
    strength_label.config(text="") # Очищаем предыдущий статус
    advice_text.config(state=tk.NORMAL) # Разрешаем редактирование поля с советами
    advice_text.delete(1.0, tk.END) # Очищаем поле советов

    if not password:
        return

    score = 0
    advice = []

    # Проверки
    if len(password) >= 8:
        score += 1
    else:
        advice.append("• Сделайте пароль длиннее (минимум 8 символов).")

    if any(c.islower() for c in password):
        score += 1
    else:
        advice.append("• Добавьте строчные буквы (a-z).")

    if any(c.isupper() for c in password):
        score += 1
    else:
        advice.append("• Добавьте заглавные буквы (A-Z).")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        advice.append("• Добавьте хотя бы одну цифру.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        advice.append("• Добавьте специальный символ (!@#$%...).")

    # Оценка сложности
    if score <= 2:
        strength = "Очень слабый"
        color = "red"
    elif score == 3:
        strength = "Слабый"
        color = "orange"
    elif score == 4:
        strength = "Средний"
        color = "blue"
    else:
        strength = "Сильный"
        color = "green"
        advice = ["✓ Отличный пароль!"] # Убираем советы, если пароль сильный

    # Выводим результат
    strength_label.config(text=f"Сложность: {strength}", fg=color)

    # Выводим советы
    if advice:
        for line in advice:
            advice_text.insert(tk.END, line + "\n")
    advice_text.config(state=tk.DISABLED) # Запрещаем редактирование поля советов


# --- Копирование в буфер обмена ---
def copy_to_clipboard():
    password = password_entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Скопировано", "Пароль скопирован в буфер обмена.")
    else:
        messagebox.showwarning("Пусто", "Нечего копировать.")


# Создаем главное окно
root = tk.Tk()
root.title("Генератор и анализатор паролей")
root.geometry("500x400")
root.resizable(False, False)


# --- Виджеты (элементы интерфейса) ---

# Поле для ввода длины
length_label = tk.Label(root, text="Длина пароля (от 8 до 32):", font=("Arial", 10))
length_label.pack(pady=(10, 0))

length_entry = tk.Entry(root, width=10, font=("Arial", 10))
length_entry.pack()
length_entry.insert(0, "12") # Значение по умолчанию

# Кнопка генерации
generate_btn = tk.Button(root, text="Сгенерировать пароль", command=generate_password, bg="lightblue")
generate_btn.pack(pady=10)

# Поле для отображения пароля
password_entry = tk.Entry(root, width=40, font=("Courier", 12), bd=2, relief=tk.GROOVE)
password_entry.pack(pady=5)
# Привязываем событие: когда пользователь печатает в поле, проверяем сложность
password_entry.bind("<KeyRelease>", lambda event: check_strength())

# Кнопка копирования
copy_btn = tk.Button(root, text="📋 Копировать", command=copy_to_clipboard)
copy_btn.pack(pady=5)

# Метка для отображения сложности
strength_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
strength_label.pack(pady=10)

# Текстовое поле для советов (выключенное для редактирования)
advice_text = tk.Text(root, height=6, width=50, wrap=tk.WORD, state=tk.DISABLED, bg="#f0f0f0")
advice_text.pack(pady=10)


# --- Главная функция ---
def main() -> None:
    # Запускаем проверку для пустого поля (чтобы ничего не висело)
    check_strength()

    # Запускаем главный цикл окна
    root.mainloop()


# Исполнение программы при прямом запуске
if __name__ == "__main__":
    main()