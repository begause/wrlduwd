"""
Random Quote Generator
Автор: Солодянников Тихон
"""

import random
import json
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

# ── Предустановленные цитаты ──────────────────────────────────────────────────
DEFAULT_QUOTES = [
    {"text": "Единственный способ делать великую работу — любить то, что ты делаешь.", "author": "Стив Джобс",      "topic": "Мотивация"},
    {"text": "Жизнь — это то, что происходит с тобой, пока ты строишь другие планы.", "author": "Джон Леннон",      "topic": "Жизнь"},
    {"text": "В середине каждой трудности кроется возможность.",                       "author": "Альберт Эйнштейн", "topic": "Мотивация"},
    {"text": "Будь собой. Все остальные уже заняты.",                                  "author": "Оскар Уайльд",     "topic": "Личность"},
    {"text": "Не считай дней — сделай каждый день считанным.",                         "author": "Мухаммед Али",     "topic": "Жизнь"},
    {"text": "Тот, кто двигается вперёд, имеет тенденцию оставаться в движении.",      "author": "Исаак Ньютон",     "topic": "Наука"},
    {"text": "Образование — самое мощное оружие, которое можно использовать, чтобы изменить мир.", "author": "Нельсон Мандела", "topic": "Образование"},
    {"text": "Воображение важнее знания.",                                              "author": "Альберт Эйнштейн", "topic": "Наука"},
    {"text": "Путешествие в тысячу миль начинается с одного шага.",                    "author": "Лао-цзы",          "topic": "Мудрость"},
    {"text": "Счастье — это когда то, что ты думаешь, что говоришь и что делаешь — в гармонии.", "author": "Махатма Ганди", "topic": "Мудрость"},
    {"text": "Жизнь прекрасна, несмотря ни на что.",                                   "author": "Лев Толстой",      "topic": "Жизнь"},
    {"text": "Нет ничего постоянного, кроме перемен.",                                 "author": "Гераклит",         "topic": "Философия"},
    {"text": "Я могу, потому что думаю, что могу.",                                    "author": "Вергилий",         "topic": "Мотивация"},
    {"text": "Человек — мера всех вещей.",                                             "author": "Протагор",         "topic": "Философия"},
    {"text": "Знание — сила.",                                                         "author": "Фрэнсис Бэкон",   "topic": "Образование"},
]


class QuoteApp(tk.Tk):
    # ── Цвета (тёмная тема) ───────────────────────────────────────────────────
    BG       = "#0d0d0d"
    SURFACE  = "#161616"
    SURFACE2 = "#1f1f1f"
    BORDER   = "#2a2a2a"
    ACCENT   = "#c8a96e"
    ACCENT2  = "#7eb8c8"
    TEXT     = "#e8e0d0"
    MUTED    = "#666666"
    DANGER   = "#c87070"

    def __init__(self):
        super().__init__()
        self.title("Random Quote Generator — Солодянников Тихон")
        self.geometry("1000x680")
        self.minsize(800, 550)
        self.configure(bg=self.BG)

        self.quotes       = list(DEFAULT_QUOTES)
        self.history      = []
        self.current      = None

        # Переменные фильтров
        self.var_author = tk.StringVar(value="Все авторы")
        self.var_topic  = tk.StringVar(value="Все темы")

        self._build_ui()
        self._refresh_filters()

    # ── Построение интерфейса ─────────────────────────────────────────────────
    def _build_ui(self):
        # Заголовок
        header = tk.Frame(self, bg=self.SURFACE, pady=12)
        header.pack(fill=tk.X)
        tk.Label(header, text="Random Quote Generator", bg=self.SURFACE,
                 fg=self.ACCENT, font=("Georgia", 16, "italic")).pack(side=tk.LEFT, padx=20)
        tk.Label(header, text="Солодянников Тихон", bg=self.SURFACE,
                 fg=self.MUTED, font=("Courier", 9)).pack(side=tk.RIGHT, padx=20)

        # Разделитель
        tk.Frame(self, bg=self.BORDER, height=1).pack(fill=tk.X)

        # Основной контейнер: левая + правая панели
        body = tk.Frame(self, bg=self.BG)
        body.pack(fill=tk.BOTH, expand=True)

        self._build_left(body)
        tk.Frame(body, bg=self.BORDER, width=1).pack(side=tk.LEFT, fill=tk.Y)
        self._build_right(body)

    def _build_left(self, parent):
        left = tk.Frame(parent, bg=self.BG, padx=28, pady=24)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Карточка цитаты
        card = tk.Frame(left, bg=self.SURFACE, bd=0, highlightthickness=1,
                        highlightbackground=self.ACCENT)
        card.pack(fill=tk.X, pady=(0, 16))

        inner = tk.Frame(card, bg=self.SURFACE, padx=24, pady=20)
        inner.pack(fill=tk.X)

        tk.Label(inner, text="\u201c", bg=self.SURFACE, fg=self.ACCENT,
                 font=("Georgia", 36)).pack(anchor=tk.W)

        self.lbl_quote = tk.Label(
            inner, text="Нажмите кнопку, чтобы получить случайную цитату...",
            bg=self.SURFACE, fg=self.MUTED, font=("Georgia", 13, "italic"),
            wraplength=560, justify=tk.LEFT
        )
        self.lbl_quote.pack(anchor=tk.W, pady=(0, 10))

        meta = tk.Frame(inner, bg=self.SURFACE)
        meta.pack(anchor=tk.W)
        self.lbl_author = tk.Label(meta, text="", bg=self.SURFACE,
                                   fg=self.ACCENT, font=("Courier", 10, "bold"))
        self.lbl_author.pack(side=tk.LEFT)
        self.lbl_topic = tk.Label(meta, text="", bg=self.SURFACE2,
                                  fg=self.ACCENT2, font=("Courier", 9),
                                  padx=6, pady=2)
        self.lbl_topic.pack(side=tk.LEFT, padx=(10, 0))

        # Фильтры
        frow = tk.Frame(left, bg=self.BG)
        frow.pack(fill=tk.X, pady=(0, 12))
        tk.Label(frow, text="ФИЛЬТР:", bg=self.BG, fg=self.MUTED,
                 font=("Courier", 8)).pack(side=tk.LEFT, padx=(0, 8))

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Dark.TCombobox",
                        fieldbackground=self.SURFACE,
                        background=self.SURFACE,
                        foreground=self.TEXT,
                        selectbackground=self.SURFACE2,
                        selectforeground=self.TEXT,
                        arrowcolor=self.ACCENT)

        self.cb_author = ttk.Combobox(frow, textvariable=self.var_author,
                                      state="readonly", width=20, style="Dark.TCombobox")
        self.cb_author.pack(side=tk.LEFT, padx=(0, 8))

        self.cb_topic = ttk.Combobox(frow, textvariable=self.var_topic,
                                     state="readonly", width=16, style="Dark.TCombobox")
        self.cb_topic.pack(side=tk.LEFT, padx=(0, 8))

        self._btn(frow, "сбросить", self._reset_filters, ghost=True).pack(side=tk.LEFT)

        # Кнопки действий
        arow = tk.Frame(left, bg=self.BG)
        arow.pack(fill=tk.X, pady=(0, 16))
        self._btn(arow, "⟳  Сгенерировать цитату", self._generate).pack(side=tk.LEFT, padx=(0, 8))
        self._btn(arow, "↓  Сохранить JSON",        self._save_history, ghost=True).pack(side=tk.LEFT, padx=(0, 8))
        self._btn(arow, "↑  Загрузить JSON",         self._load_history, ghost=True).pack(side=tk.LEFT, padx=(0, 8))
        self._btn(arow, "✕  Очистить историю",       self._clear_history, danger=True).pack(side=tk.LEFT)

        # Форма добавления цитаты
        add = tk.Frame(left, bg=self.SURFACE, padx=16, pady=14,
                       highlightthickness=1, highlightbackground=self.BORDER)
        add.pack(fill=tk.X)
        tk.Label(add, text="+ ДОБАВИТЬ СВОЮ ЦИТАТУ", bg=self.SURFACE,
                 fg=self.MUTED, font=("Courier", 8)).pack(anchor=tk.W, pady=(0, 10))

        row1 = tk.Frame(add, bg=self.SURFACE)
        row1.pack(fill=tk.X, pady=(0, 6))
        tk.Label(row1, text="ТЕКСТ", bg=self.SURFACE, fg=self.MUTED,
                 font=("Courier", 7)).pack(anchor=tk.W)
        self.ent_text = self._entry(row1)
        self.ent_text.pack(fill=tk.X)

        row2 = tk.Frame(add, bg=self.SURFACE)
        row2.pack(fill=tk.X, pady=(0, 6))
        col_a = tk.Frame(row2, bg=self.SURFACE)
        col_a.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        tk.Label(col_a, text="АВТОР", bg=self.SURFACE, fg=self.MUTED,
                 font=("Courier", 7)).pack(anchor=tk.W)
        self.ent_author = self._entry(col_a)
        self.ent_author.pack(fill=tk.X)

        col_t = tk.Frame(row2, bg=self.SURFACE)
        col_t.pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Label(col_t, text="ТЕМА", bg=self.SURFACE, fg=self.MUTED,
                 font=("Courier", 7)).pack(anchor=tk.W)
        self.ent_topic = self._entry(col_t)
        self.ent_topic.pack(fill=tk.X)

        self.lbl_error = tk.Label(add, text="", bg=self.SURFACE,
                                  fg=self.DANGER, font=("Courier", 8))
        self.lbl_error.pack(anchor=tk.W)

        self._btn(add, "Добавить цитату", self._add_quote).pack(anchor=tk.W, pady=(8, 0))

    def _build_right(self, parent):
        right = tk.Frame(parent, bg=self.BG, width=300)
        right.pack(side=tk.LEFT, fill=tk.BOTH)
        right.pack_propagate(False)

        # Заголовок панели
        hdr = tk.Frame(right, bg=self.SURFACE, padx=16, pady=10)
        hdr.pack(fill=tk.X)
        tk.Label(hdr, text="ИСТОРИЯ", bg=self.SURFACE, fg=self.MUTED,
                 font=("Courier", 8)).pack(side=tk.LEFT)
        self.lbl_count = tk.Label(hdr, text="0", bg=self.SURFACE2,
                                  fg=self.ACCENT, font=("Courier", 8), padx=6, pady=2)
        self.lbl_count.pack(side=tk.RIGHT)

        tk.Frame(right, bg=self.BORDER, height=1).pack(fill=tk.X)

        # Список истории с прокруткой
        frame = tk.Frame(right, bg=self.BG)
        frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(frame, bg=self.SURFACE, troughcolor=self.BG,
                                 activebackground=self.BORDER, width=6, bd=0)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox = tk.Listbox(
            frame, bg=self.BG, fg=self.TEXT,
            selectbackground=self.SURFACE, selectforeground=self.ACCENT,
            font=("Courier", 9), bd=0, highlightthickness=0,
            activestyle="none", yscrollcommand=scrollbar.set
        )
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox.yview)
        self.listbox.bind("<<ListboxSelect>>", self._on_history_select)

    # ── Вспомогательные виджеты ───────────────────────────────────────────────
    def _btn(self, parent, text, cmd, ghost=False, danger=False):
        if danger:
            bg, fg, abg = self.BG, self.DANGER, self.SURFACE
        elif ghost:
            bg, fg, abg = self.BG, self.MUTED, self.SURFACE
        else:
            bg, fg, abg = self.ACCENT, self.BG, "#d4b87a"
        b = tk.Button(parent, text=text, command=cmd,
                      bg=bg, fg=fg, activebackground=abg, activeforeground=fg,
                      font=("Courier", 9, "bold"), bd=0, padx=12, pady=7,
                      cursor="hand2", relief=tk.FLAT)
        if ghost or danger:
            b.config(highlightthickness=1, highlightbackground=self.BORDER)
        return b

    def _entry(self, parent):
        e = tk.Entry(parent, bg=self.SURFACE2, fg=self.TEXT,
                     insertbackground=self.TEXT, font=("Courier", 10),
                     bd=0, highlightthickness=1, highlightbackground=self.BORDER,
                     relief=tk.FLAT)
        return e

    # ── Логика ────────────────────────────────────────────────────────────────
    def _generate(self):
        author_f = self.var_author.get()
        topic_f  = self.var_topic.get()

        pool = [q for q in self.quotes
                if (author_f in ("Все авторы", "") or q["author"] == author_f)
                and (topic_f  in ("Все темы", "")  or q["topic"]  == topic_f)]

        if not pool:
            messagebox.showwarning("Фильтр", "Цитат по выбранным фильтрам не найдено.")
            return

        if len(pool) > 1 and self.current:
            pool = [q for q in pool if q["text"] != self.current["text"]] or pool

        q = random.choice(pool)
        self.current = q

        self.lbl_quote.config(text=q["text"], fg=self.TEXT,
                              font=("Georgia", 13, "italic"))
        self.lbl_author.config(text=f"— {q['author']}")
        self.lbl_topic.config(text=q["topic"])

        # Добавляем в историю
        entry = {**q, "timestamp": datetime.now().strftime("%H:%M")}
        self.history.insert(0, entry)
        self._refresh_history_list()

    def _on_history_select(self, event):
        sel = self.listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        if idx >= len(self.history):
            return
        q = self.history[idx]
        self.current = q
        self.lbl_quote.config(text=q["text"], fg=self.TEXT,
                              font=("Georgia", 13, "italic"))
        self.lbl_author.config(text=f"— {q['author']}")
        self.lbl_topic.config(text=q["topic"])

    def _clear_history(self):
        if not self.history:
            return
        if messagebox.askyesno("Очистить", "Очистить всю историю?"):
            self.history.clear()
            self._refresh_history_list()

    def _reset_filters(self):
        self.var_author.set("Все авторы")
        self.var_topic.set("Все темы")

    def _refresh_filters(self):
        authors = sorted({q["author"] for q in self.quotes})
        topics  = sorted({q["topic"]  for q in self.quotes})
        self.cb_author["values"] = ["Все авторы"] + authors
        self.cb_topic["values"]  = ["Все темы"]   + topics

    def _refresh_history_list(self):
        self.listbox.delete(0, tk.END)
        for h in self.history:
            short = h["text"][:45] + "…" if len(h["text"]) > 45 else h["text"]
            self.listbox.insert(tk.END, f"[{h['timestamp']}] {short}")
            self.listbox.insert(tk.END, f"          {h['author']} · {h['topic']}")
            self.listbox.insert(tk.END, "")
        self.lbl_count.config(text=str(len(self.history)))

    def _add_quote(self):
        text   = self.ent_text.get().strip()
        author = self.ent_author.get().strip()
        topic  = self.ent_topic.get().strip()

        if not text or not author or not topic:
            self.lbl_error.config(text="⚠ Заполните все три поля: текст, автор и тема.")
            return

        self.lbl_error.config(text="")
        self.quotes.append({"text": text, "author": author, "topic": topic})
        self._refresh_filters()

        self.ent_text.delete(0, tk.END)
        self.ent_author.delete(0, tk.END)
        self.ent_topic.delete(0, tk.END)
        messagebox.showinfo("Добавлено", f'Цитата «{author}» добавлена!')

    def _save_history(self):
        if not self.history:
            messagebox.showwarning("Сохранение", "История пуста — нечего сохранять.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")],
            initialfile="quote-history.json"
        )
        if not path:
            return
        data = {"history": self.history, "exportedAt": datetime.now().isoformat()}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        messagebox.showinfo("Сохранено", f"История сохранена:\n{path}")

    def _load_history(self):
        path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if not path:
            return
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            if "history" not in data or not isinstance(data["history"], list):
                raise ValueError("Неверный формат файла")
            self.history = data["history"]
            self._refresh_history_list()
            messagebox.showinfo("Загружено", f"Загружено {len(self.history)} записей.")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить файл:\n{e}")


# ── Точка входа ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = QuoteApp()
    app.mainloop()
