#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                     QUADRATIC FUNCTION CALCULATOR PRO                        ║
║                          Версия 2.0 | Professional Edition                   ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Мощный инструмент для анализа квадратичных функций с визуализацией          ║
║  © 2024 Professional Software Solutions                                      ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib
matplotlib.use('TkAgg')

# Настройка стиля для русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'


class ModernStyle:
    """Класс для хранения современных стилей интерфейса"""
    
    # Цветовая палитра
    BG_DARK = "#1a1a2e"
    BG_MEDIUM = "#16213e"
    BG_LIGHT = "#0f3460"
    ACCENT = "#e94560"
    ACCENT_HOVER = "#ff6b6b"
    TEXT_PRIMARY = "#ffffff"
    TEXT_SECONDARY = "#a0a0a0"
    SUCCESS = "#00d26a"
    WARNING = "#ffc107"
    ERROR = "#ff4757"
    
    # Градиентные цвета для графика
    GRAPH_COLORS = ['#e94560', '#00d26a', '#4facfe', '#f093fb', '#5ee7df']


class QuadraticCalculatorPro:
    """Главный класс приложения для работы с квадратичными функциями"""
    
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.create_styles()
        self.build_interface()
        self.history = []
        
    def setup_window(self):
        """Настройка главного окна"""
        self.root.title("⚡ Quadratic Calculator Pro")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        self.root.configure(bg=ModernStyle.BG_DARK)
        
        # Центрирование окна
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def create_styles(self):
        """Создание стилей для виджетов"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Стиль для рамок
        style.configure('Dark.TFrame', background=ModernStyle.BG_DARK)
        style.configure('Medium.TFrame', background=ModernStyle.BG_MEDIUM)
        style.configure('Card.TFrame', background=ModernStyle.BG_LIGHT)
        
        # Стиль для меток
        style.configure('Title.TLabel', 
                       background=ModernStyle.BG_DARK,
                       foreground=ModernStyle.TEXT_PRIMARY,
                       font=('Segoe UI', 24, 'bold'))
        
        style.configure('Subtitle.TLabel',
                       background=ModernStyle.BG_DARK,
                       foreground=ModernStyle.ACCENT,
                       font=('Segoe UI', 12, 'bold'))
        
        style.configure('Info.TLabel',
                       background=ModernStyle.BG_MEDIUM,
                       foreground=ModernStyle.TEXT_PRIMARY,
                       font=('Segoe UI', 11))
        
        style.configure('Result.TLabel',
                       background=ModernStyle.BG_LIGHT,
                       foreground=ModernStyle.TEXT_PRIMARY,
                       font=('Segoe UI', 12, 'bold'))
        
        style.configure('Value.TLabel',
                       background=ModernStyle.BG_LIGHT,
                       foreground=ModernStyle.ACCENT,
                       font=('Segoe UI', 14, 'bold'))
        
        # Стиль для кнопок
        style.configure('Accent.TButton',
                       background=ModernStyle.ACCENT,
                       foreground=ModernStyle.TEXT_PRIMARY,
                       font=('Segoe UI', 11, 'bold'),
                       padding=(20, 10))
        
        style.map('Accent.TButton',
                 background=[('active', ModernStyle.ACCENT_HOVER)],
                 foreground=[('active', ModernStyle.TEXT_PRIMARY)])
        
        # Стиль для полей ввода
        style.configure('Modern.TEntry',
                       fieldbackground=ModernStyle.BG_LIGHT,
                       foreground=ModernStyle.TEXT_PRIMARY,
                       insertcolor=ModernStyle.TEXT_PRIMARY,
                       font=('Segoe UI', 14))
        
    def build_interface(self):
        """Построение интерфейса приложения"""
        # Главный контейнер
        main_container = ttk.Frame(self.root, style='Dark.TFrame')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Заголовок
        self.create_header(main_container)
        
        # Основной контент
        content_frame = ttk.Frame(main_container, style='Dark.TFrame')
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        # Левая панель - ввод данных
        left_panel = ttk.Frame(content_frame, style='Medium.TFrame', width=350)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 20))
        left_panel.pack_propagate(False)
        
        self.create_input_panel(left_panel)
        
        # Правая панель - результаты и график
        right_panel = ttk.Frame(content_frame, style='Dark.TFrame')
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.create_results_panel(right_panel)
        
    def create_header(self, parent):
        """Создание заголовка приложения"""
        header_frame = ttk.Frame(parent, style='Dark.TFrame')
        header_frame.pack(fill=tk.X)
        
        # Логотип и название
        title_frame = ttk.Frame(header_frame, style='Dark.TFrame')
        title_frame.pack(side=tk.LEFT)
        
        title_label = ttk.Label(title_frame, 
                               text="⚡ Quadratic Calculator Pro",
                               style='Title.TLabel')
        title_label.pack(side=tk.LEFT)
        
        # Подзаголовок
        subtitle = ttk.Label(header_frame,
                            text="Профессиональный анализ квадратичных функций",
                            style='Subtitle.TLabel')
        subtitle.pack(side=tk.LEFT, padx=(20, 0), pady=(10, 0))
        
        # Разделитель
        separator = ttk.Separator(parent, orient='horizontal')
        separator.pack(fill=tk.X, pady=(15, 0))
        
    def create_input_panel(self, parent):
        """Создание панели ввода коэффициентов"""
        # Заголовок панели
        header = ttk.Label(parent, text="📐 Ввод функции",
                          style='Result.TLabel',
                          background=ModernStyle.BG_MEDIUM)
        header.pack(pady=(20, 15))
        
        # Формула
        formula_frame = ttk.Frame(parent, style='Medium.TFrame')
        formula_frame.pack(pady=(0, 20))
        
        formula_label = tk.Label(formula_frame,
                                text="f(x) = ax² + bx + c",
                                font=('Consolas', 16, 'bold'),
                                bg=ModernStyle.BG_MEDIUM,
                                fg=ModernStyle.ACCENT)
        formula_label.pack()
        
        # Карточка ввода коэффициентов
        input_card = ttk.Frame(parent, style='Card.TFrame')
        input_card.pack(fill=tk.X, padx=20, pady=10)
        
        # Стиль для внутренних меток
        label_style = {'background': ModernStyle.BG_LIGHT, 
                      'foreground': ModernStyle.TEXT_PRIMARY,
                      'font': ('Segoe UI', 12)}
        
        # Ввод коэффициента a
        self.create_coefficient_input(input_card, "Коэффициент a:", 'a', 0)
        
        # Ввод коэффициента b
        self.create_coefficient_input(input_card, "Коэффициент b:", 'b', 1)
        
        # Ввод коэффициента c
        self.create_coefficient_input(input_card, "Коэффициент c:", 'c', 2)
        
        # Кнопки действий
        buttons_frame = ttk.Frame(parent, style='Medium.TFrame')
        buttons_frame.pack(pady=25)
        
        # Кнопка расчета
        calc_btn = tk.Button(buttons_frame,
                            text="🚀 РАССЧИТАТЬ",
                            font=('Segoe UI', 12, 'bold'),
                            bg=ModernStyle.ACCENT,
                            fg=ModernStyle.TEXT_PRIMARY,
                            activebackground=ModernStyle.ACCENT_HOVER,
                            activeforeground=ModernStyle.TEXT_PRIMARY,
                            relief=tk.FLAT,
                            cursor='hand2',
                            width=18,
                            height=2,
                            command=self.calculate)
        calc_btn.pack(pady=5)
        
        # Кнопка очистки
        clear_btn = tk.Button(buttons_frame,
                             text="🗑️ ОЧИСТИТЬ",
                             font=('Segoe UI', 10),
                             bg=ModernStyle.BG_LIGHT,
                             fg=ModernStyle.TEXT_SECONDARY,
                             activebackground=ModernStyle.BG_DARK,
                             activeforeground=ModernStyle.TEXT_PRIMARY,
                             relief=tk.FLAT,
                             cursor='hand2',
                             width=18,
                             height=1,
                             command=self.clear_all)
        clear_btn.pack(pady=5)
        
        # История вычислений
        self.create_history_panel(parent)
        
    def create_coefficient_input(self, parent, label_text, var_name, index):
        """Создание поля ввода коэффициента"""
        frame = ttk.Frame(parent, style='Card.TFrame')
        frame.pack(fill=tk.X, padx=15, pady=10)
        
        label = tk.Label(frame, text=label_text,
                        font=('Segoe UI', 11),
                        bg=ModernStyle.BG_LIGHT,
                        fg=ModernStyle.TEXT_SECONDARY)
        label.pack(anchor='w', pady=(5, 0))
        
        entry = tk.Entry(frame,
                        font=('Segoe UI', 14),
                        bg=ModernStyle.BG_DARK,
                        fg=ModernStyle.TEXT_PRIMARY,
                        insertbackground=ModernStyle.TEXT_PRIMARY,
                        relief=tk.FLAT,
                        width=15)
        entry.pack(fill=tk.X, pady=(5, 5), ipady=8)
        
        # Привязка Enter к расчету
        entry.bind('<Return>', lambda e: self.calculate())
        
        setattr(self, f'entry_{var_name}', entry)
        
    def create_history_panel(self, parent):
        """Создание панели истории вычислений"""
        history_frame = ttk.Frame(parent, style='Card.TFrame')
        history_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        header = tk.Label(history_frame,
                         text="📜 История",
                         font=('Segoe UI', 11, 'bold'),
                         bg=ModernStyle.BG_LIGHT,
                         fg=ModernStyle.TEXT_PRIMARY)
        header.pack(pady=(10, 5))
        
        self.history_list = tk.Listbox(history_frame,
                                       font=('Consolas', 9),
                                       bg=ModernStyle.BG_DARK,
                                       fg=ModernStyle.TEXT_SECONDARY,
                                       selectbackground=ModernStyle.ACCENT,
                                       selectforeground=ModernStyle.TEXT_PRIMARY,
                                       relief=tk.FLAT,
                                       height=6)
        self.history_list.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
    def create_results_panel(self, parent):
        """Создание панели результатов"""
        # Верхняя часть - результаты
        results_frame = ttk.Frame(parent, style='Medium.TFrame')
        results_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Заголовок результатов
        results_header = tk.Label(results_frame,
                                 text="📊 Результаты анализа",
                                 font=('Segoe UI', 14, 'bold'),
                                 bg=ModernStyle.BG_MEDIUM,
                                 fg=ModernStyle.ACCENT)
        results_header.pack(pady=(15, 10))
        
        # Контейнер для результатов
        self.results_container = ttk.Frame(results_frame, style='Medium.TFrame')
        self.results_container.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        # Создаем карточки результатов
        self.create_result_cards()
        
        # Нижняя часть - график
        graph_frame = ttk.Frame(parent, style='Card.TFrame')
        graph_frame.pack(fill=tk.BOTH, expand=True)
        
        graph_header = tk.Label(graph_frame,
                               text="📈 График функции",
                               font=('Segoe UI', 12, 'bold'),
                               bg=ModernStyle.BG_LIGHT,
                               fg=ModernStyle.TEXT_PRIMARY)
        graph_header.pack(pady=(10, 5))
        
        # Создание графика
        self.create_graph(graph_frame)
        
    def create_result_cards(self):
        """Создание карточек для отображения результатов"""
        cards_data = [
            ("discriminant", "Дискриминант", "D = ?"),
            ("roots", "Корни уравнения", "x₁, x₂ = ?"),
            ("vertex", "Вершина параболы", "(x₀, y₀) = ?"),
            ("direction", "Направление ветвей", "?"),
            ("intersection_y", "Пересечение с OY", "?")
        ]
        
        for i, (name, title, default) in enumerate(cards_data):
            card = ttk.Frame(self.results_container, style='Card.TFrame')
            card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
            
            title_label = tk.Label(card,
                                  text=title,
                                  font=('Segoe UI', 10),
                                  bg=ModernStyle.BG_LIGHT,
                                  fg=ModernStyle.TEXT_SECONDARY)
            title_label.pack(pady=(10, 5))
            
            value_label = tk.Label(card,
                                  text=default,
                                  font=('Segoe UI', 11, 'bold'),
                                  bg=ModernStyle.BG_LIGHT,
                                  fg=ModernStyle.ACCENT,
                                  wraplength=150)
            value_label.pack(pady=(0, 10), padx=10)
            
            setattr(self, f'label_{name}', value_label)
            
    def create_graph(self, parent):
        """Создание области для графика"""
        self.fig = Figure(figsize=(8, 4), dpi=100, facecolor=ModernStyle.BG_DARK)
        self.ax = self.fig.add_subplot(111)
        
        self.setup_graph_style()
        
        canvas_frame = ttk.Frame(parent, style='Card.TFrame')
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=canvas_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
    def setup_graph_style(self):
        """Настройка стиля графика"""
        self.ax.set_facecolor(ModernStyle.BG_DARK)
        self.ax.tick_params(colors=ModernStyle.TEXT_SECONDARY)
        self.ax.spines['bottom'].set_color(ModernStyle.TEXT_SECONDARY)
        self.ax.spines['top'].set_color(ModernStyle.TEXT_SECONDARY)
        self.ax.spines['left'].set_color(ModernStyle.TEXT_SECONDARY)
        self.ax.spines['right'].set_color(ModernStyle.TEXT_SECONDARY)
        self.ax.grid(True, alpha=0.2, color=ModernStyle.TEXT_SECONDARY)
        self.ax.set_xlabel('x', color=ModernStyle.TEXT_PRIMARY, fontsize=10)
        self.ax.set_ylabel('y', color=ModernStyle.TEXT_PRIMARY, fontsize=10)
        
    def calculate(self):
        """Основная функция расчета"""
        try:
            # Получение коэффициентов
            a = float(self.entry_a.get().replace(',', '.'))
            b = float(self.entry_b.get().replace(',', '.'))
            c = float(self.entry_c.get().replace(',', '.'))
            
            if a == 0:
                messagebox.showwarning("⚠️ Внимание", 
                                      "Коэффициент 'a' не может быть равен 0\nдля квадратного уравнения!")
                return
            
            # Создание объекта квадратичного уравнения
            quadratic = QuadraticFunction(a, b, c)
            
            # Обновление результатов
            self.update_results(quadratic)
            
            # Построение графика
            self.plot_function(quadratic)
            
            # Добавление в историю
            self.add_to_history(quadratic)
            
        except ValueError:
            messagebox.showerror("❌ Ошибка", 
                               "Пожалуйста, введите корректные числовые значения!")
            
    def update_results(self, qf):
        """Обновление карточек результатов"""
        # Дискриминант
        d = qf.discriminant()
        d_text = f"D = {d:.4f}"
        d_color = ModernStyle.SUCCESS if d > 0 else (ModernStyle.WARNING if d == 0 else ModernStyle.ERROR)
        self.label_discriminant.config(text=d_text, fg=d_color)
        
        # Корни
        roots = qf.roots()
        if len(roots) == 2:
            roots_text = f"x₁ = {roots[0]:.4f}\nx₂ = {roots[1]:.4f}"
        elif len(roots) == 1:
            roots_text = f"x = {roots[0]:.4f}"
        else:
            roots_text = "Нет действительных корней"
        self.label_roots.config(text=roots_text)
        
        # Вершина
        vertex = qf.vertex()
        self.label_vertex.config(text=f"({vertex[0]:.4f}, {vertex[1]:.4f})")
        
        # Направление ветвей
        direction = "↑ Вверх" if qf.a > 0 else "↓ Вниз"
        self.label_direction.config(text=direction)
        
        # Пересечение с OY
        self.label_intersection_y.config(text=f"(0, {qf.c:.4f})")
        
    def plot_function(self, qf):
        """Построение графика функции"""
        self.ax.clear()
        self.setup_graph_style()
        
        # Вычисление диапазона x
        vertex = qf.vertex()
        x_range = max(5, abs(vertex[0]) * 2, math.sqrt(abs(qf.discriminant())) * 2 if qf.discriminant() > 0 else 5)
        
        x_min = vertex[0] - x_range
        x_max = vertex[0] + x_range
        
        # Создание точек для графика
        x = [x_min + i * (x_max - x_min) / 500 for i in range(501)]
        y = [qf.calculate(xi) for xi in x]
        
        # Построение параболы
        self.ax.plot(x, y, color=ModernStyle.ACCENT, linewidth=2.5, label=f'y = {qf.a}x² + {qf.b}x + {qf.c}')
        
        # Отметка вершины
        self.ax.scatter([vertex[0]], [vertex[1]], color=ModernStyle.SUCCESS, s=100, zorder=5, marker='o')
        self.ax.annotate(f'Вершина\n({vertex[0]:.2f}, {vertex[1]:.2f})', 
                        xy=(vertex[0], vertex[1]),
                        xytext=(vertex[0] + x_range/5, vertex[1] + x_range/5),
                        color=ModernStyle.SUCCESS,
                        fontsize=9,
                        arrowprops=dict(arrowstyle='->', color=ModernStyle.SUCCESS, alpha=0.7))
        
        # Отметка корней
        roots = qf.roots()
        for i, root in enumerate(roots):
            self.ax.scatter([root], [0], color=ModernStyle.WARNING, s=80, zorder=5, marker='s')
            self.ax.annotate(f'x{i+1}={root:.2f}', 
                           xy=(root, 0),
                           xytext=(root, -x_range/5),
                           color=ModernStyle.WARNING,
                           fontsize=9,
                           ha='center')
        
        # Отметка пересечения с OY
        self.ax.scatter([0], [qf.c], color='#4facfe', s=80, zorder=5, marker='^')
        
        # Оси координат
        self.ax.axhline(y=0, color=ModernStyle.TEXT_SECONDARY, linewidth=0.8, alpha=0.5)
        self.ax.axvline(x=0, color=ModernStyle.TEXT_SECONDARY, linewidth=0.8, alpha=0.5)
        
        # Настройка графика
        self.ax.set_title('График квадратичной функции', color=ModernStyle.TEXT_PRIMARY, fontsize=11)
        self.ax.legend(loc='upper right', facecolor=ModernStyle.BG_DARK, 
                      edgecolor=ModernStyle.TEXT_SECONDARY,
                      labelcolor=ModernStyle.TEXT_PRIMARY)
        
        self.fig.tight_layout()
        self.canvas.draw()
        
    def add_to_history(self, qf):
        """Добавление вычисления в историю"""
        entry = f"{qf.a}x² + {qf.b}x + {qf.c}"
        self.history.insert(0, entry)
        self.history_list.insert(0, entry)
        
        if self.history_list.size() > 10:
            self.history_list.delete(10, tk.END)
            
    def clear_all(self):
        """Очистка всех полей"""
        self.entry_a.delete(0, tk.END)
        self.entry_b.delete(0, tk.END)
        self.entry_c.delete(0, tk.END)
        
        # Сброс результатов
        self.label_discriminant.config(text="D = ?", fg=ModernStyle.ACCENT)
        self.label_roots.config(text="x₁, x₂ = ?")
        self.label_vertex.config(text="(x₀, y₀) = ?")
        self.label_direction.config(text="?")
        self.label_intersection_y.config(text="?")
        
        # Очистка графика
        self.ax.clear()
        self.setup_graph_style()
        self.canvas.draw()


class QuadraticFunction:
    """Класс для работы с квадратичной функцией"""
    
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
        
    def discriminant(self):
        """Вычисление дискриминанта"""
        return self.b ** 2 - 4 * self.a * self.c
    
    def roots(self):
        """Вычисление корней уравнения"""
        d = self.discriminant()
        
        if d > 0:
            x1 = (-self.b + math.sqrt(d)) / (2 * self.a)
            x2 = (-self.b - math.sqrt(d)) / (2 * self.a)
            return [x1, x2]
        elif d == 0:
            x = -self.b / (2 * self.a)
            return [x]
        else:
            return []
    
    def vertex(self):
        """Координаты вершины параболы"""
        x0 = -self.b / (2 * self.a)
        y0 = self.calculate(x0)
        return (x0, y0)
    
    def calculate(self, x):
        """Вычисление значения функции в точке x"""
        return self.a * x ** 2 + self.b * x + self.c


def main():
    """Точка входа в приложение"""
    root = tk.Tk()
    
    # Установка иконки (если есть)
    try:
        root.iconbitmap('')
    except:
        pass
    
    app = QuadraticCalculatorPro(root)
    
    # Анимация появления окна
    root.attributes('-alpha', 0.0)
    for i in range(1, 11):
        root.attributes('-alpha', i / 10)
        root.update()
        root.after(20)
    
    root.mainloop()


if __name__ == "__main__":
    main()
