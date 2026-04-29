import tkinter as tk
from tkinter import ttk, messagebox

from validator import validate_date, validate_temperature
from storage import load_data, save_data


def on_add():
    """Обработчик кнопки «Добавить запись»: валидирует и сохраняет запись о погоде."""
    date = date_entry.get().strip()
    temp = temp_entry.get().strip()
    desc = desc_entry.get().strip()
    rain = rain_var.get()

    if not date:
        messagebox.showerror("Ошибка", "Введите дату.")
        return
    if not validate_date(date):
        messagebox.showerror("Ошибка", "Дата должна быть в формате YYYY-MM-DD.")
        return
    if not temp:
        messagebox.showerror("Ошибка", "Введите температуру.")
        return
    if not validate_temperature(temp):
        messagebox.showerror("Ошибка", "Температура должна быть числом.")
        return
    if not desc:
        messagebox.showerror("Ошибка", "Описание погоды не должно быть пустым.")
        return

    record = {
        "date": date,
        "temperature": float(temp.replace(",", ".")),
        "description": desc,
        "rain": bool(rain),
    }
    all_records.append(record)
    save_data(all_records)
    date_entry.delete(0, tk.END)
    temp_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)
    rain_var.set(0)
    apply_filter()


def apply_filter():
    """Применяет фильтр по дате и минимальной температуре."""
    filter_date = filter_date_entry.get().strip()
    filter_temp = filter_temp_entry.get().strip()

    filtered = all_records[:]
    if filter_date:
        filtered = [r for r in filtered if r["date"] == filter_date]
    if filter_temp:
        try:
            min_temp = float(filter_temp.replace(",", "."))
            filtered = [r for r in filtered if r["temperature"] > min_temp]
        except ValueError:
            messagebox.showerror("Ошибка", "Минимальная температура для фильтра должна быть числом.")
            return

    refresh_table(filtered)


def clear_filter():
    """Сбрасывает фильтры и показывает все записи."""
    filter_date_entry.delete(0, tk.END)
    filter_temp_entry.delete(0, tk.END)
    refresh_table(all_records)


def refresh_table(records):
    """Перерисовывает таблицу записей о погоде."""
    for row in tree.get_children():
        tree.delete(row)
    for rec in records:
        tree.insert(
            "", tk.END,
            values=(
                rec["date"],
                f'{rec["temperature"]:+.1f}°C',
                rec["description"],
                "Да" if rec.get("rain") else "Нет",
            ),
        )


# ── Главное окно ──────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Weather Diary — Дневник погоды")
root.geometry("720x620")
root.resizable(False, False)

# ── Форма добавления ──────────────────────────────────────────────────────────
form = tk.LabelFrame(root, text="Добавить запись", padx=10, pady=8)
form.pack(fill=tk.X, padx=12, pady=8)

tk.Label(form, text="Дата (YYYY-MM-DD):").grid(row=0, column=0, sticky=tk.W, pady=3)
date_entry = tk.Entry(form, width=20)
date_entry.grid(row=0, column=1, sticky=tk.W, padx=6)

tk.Label(form, text="Температура (°C):").grid(row=1, column=0, sticky=tk.W, pady=3)
temp_entry = tk.Entry(form, width=20)
temp_entry.grid(row=1, column=1, sticky=tk.W, padx=6)

tk.Label(form, text="Описание погоды:").grid(row=2, column=0, sticky=tk.W, pady=3)
desc_entry = tk.Entry(form, width=36)
desc_entry.grid(row=2, column=1, sticky=tk.W, padx=6)

rain_var = tk.IntVar()
tk.Checkbutton(form, text="Осадки (дождь/снег)", variable=rain_var).grid(
    row=3, column=0, columnspan=2, sticky=tk.W, pady=4)

tk.Button(
    form, text="➕  Добавить запись", command=on_add,
    bg="#03A9F4", fg="white", padx=12, pady=4,
).grid(row=4, column=0, columnspan=2, pady=8)

# ── Фильтр ────────────────────────────────────────────────────────────────────
flt = tk.LabelFrame(root, text="Фильтрация", padx=10, pady=6)
flt.pack(fill=tk.X, padx=12, pady=4)

tk.Label(flt, text="Дата:").grid(row=0, column=0, sticky=tk.W)
filter_date_entry = tk.Entry(flt, width=14)
filter_date_entry.grid(row=0, column=1, padx=6)

tk.Label(flt, text="Темп. выше (°C):").grid(row=0, column=2, sticky=tk.W, padx=(12, 0))
filter_temp_entry = tk.Entry(flt, width=10)
filter_temp_entry.grid(row=0, column=3, padx=6)

tk.Button(flt, text="Применить", command=apply_filter, padx=8).grid(row=0, column=4, padx=4)
tk.Button(flt, text="Сбросить", command=clear_filter, padx=8).grid(row=0, column=5, padx=4)

# ── Таблица ───────────────────────────────────────────────────────────────────
tbl_frm = tk.LabelFrame(root, text="Записи о погоде", padx=8, pady=6)
tbl_frm.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)

columns = ("Дата", "Температура", "Описание", "Осадки")
tree = ttk.Treeview(tbl_frm, columns=columns, show="headings", height=12)
for col, w in zip(columns, [120, 110, 280, 80]):
    tree.heading(col, text=col)
    tree.column(col, width=w, anchor=tk.CENTER)

sb = ttk.Scrollbar(tbl_frm, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscrollcommand=sb.set)
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
sb.pack(side=tk.RIGHT, fill=tk.Y)

# ── Загрузка данных ───────────────────────────────────────────────────────────
all_records = load_data()
refresh_table(all_records)

root.mainloop()
