from tkinter import *
import math

# Параметры сетки
CELL_SIZE = 20
OFFSET_X = 50
OFFSET_Y = 50
GRID_WIDTH = 30
GRID_HEIGHT = 20


def bresenham_circle(xc, yc, r):
    pixels = []
    x = 0
    y = r

    # Начальное значение d для точки M = (1, r-0.5) - средняя точка
    # d = (1)² + (r-0.5)² - r² = 1 + r² - r + 0.25 - r² = 1.25 - r - вставим нашу точку в функцию окр
    # Умножаем на 4, чтобы избавиться от дробей
    #d - есть отклонение от функции окружности от растровой точки + сва d<0 d>0 d=0
    d = 1 - r  # Упрощенная форма: 1.25 - r округляем до 1 - r

    # Добавляем начальную точку
    pixels.append((x, y))

    while x <= y:
        if d < 0:
            x += 1
            # Обновляем d: d = d + 2*x + 1 чтобы не пересчитывать заново F(x, y)
            #Δd = d_new - d_old = (x+2)² - (x+1)² = 2x + 3
            d = d + 2 * x + 1
        else:
            x += 1
            y -= 1
            # Обновляем d: d = d + 2*x - 2*y + 1 чтобы не пересчитывать заново F(x, y)
            # Δd = (2x + 3) + (-2y + 2) = 2x - 2y + 5
            d = d + 2 * x - 2 * y + 1

        # Добавляем точку
        pixels.append((x, y))

    # Используем симметрию для получения всех 8 октантов
    full_circle = []
    for x, y in pixels:
        full_circle.append((xc + x, yc + y))
        full_circle.append((xc + y, yc + x))
        full_circle.append((xc + y, yc - x))
        full_circle.append((xc + x, yc - y))
        full_circle.append((xc - x, yc - y))
        full_circle.append((xc - y, yc - x))
        full_circle.append((xc - y, yc + x))
        full_circle.append((xc - x, yc + y))

    full_circle = list(set(full_circle))

    return full_circle


def draw_grid():
    canvas.delete("all")
    width = OFFSET_X + GRID_WIDTH * CELL_SIZE
    height = OFFSET_Y + GRID_HEIGHT * CELL_SIZE

    # Вертикальные линии
    for i in range(GRID_WIDTH + 1):
        x = OFFSET_X + i * CELL_SIZE
        canvas.create_line(x, OFFSET_Y, x, height, fill='gray')
        if i < GRID_WIDTH:
            canvas.create_text(x + CELL_SIZE // 2, OFFSET_Y - 10,
                               text=str(i), font=("Arial", 9))

    # Горизонтальные линии
    for i in range(GRID_HEIGHT + 1):
        y = OFFSET_Y + i * CELL_SIZE
        canvas.create_line(OFFSET_X, y, width, y, fill='gray')
        if i < GRID_HEIGHT:
            canvas.create_text(OFFSET_X - 15, y + CELL_SIZE // 2,
                               text=str(i), font=("Arial", 9))

    # Рисуем точки на пересечениях (узлы сетки)
    for i in range(GRID_WIDTH + 1):
        for j in range(GRID_HEIGHT + 1):
            x = OFFSET_X + i * CELL_SIZE
            y = OFFSET_Y + j * CELL_SIZE
            canvas.create_oval(x - 2, y - 2, x + 2, y + 2,
                               fill='lightgray', outline='lightgray')

    # Граница
    canvas.create_rectangle(OFFSET_X, OFFSET_Y, width, height, outline='black', width=2)


def draw_point(x, y, color='red', size=6):
    """Рисует точку на пересечении сетки"""
    point_x = OFFSET_X + x * CELL_SIZE
    point_y = OFFSET_Y + y * CELL_SIZE
    r = size // 2
    canvas.create_oval(point_x - r, point_y - r,
                       point_x + r, point_y + r,
                       fill=color, outline=color)


def draw_ideal_circle(xc, yc, radius):
    """Рисует идеальную окружность (синяя пунктирная)"""
    # Преобразуем координаты центра в пиксели
    center_x = OFFSET_X + xc * CELL_SIZE
    center_y = OFFSET_Y + yc * CELL_SIZE

    # Рисуем окружность через эллипс (для идеальной формы)
    r_pixel = radius * CELL_SIZE
    canvas.create_oval(center_x - r_pixel, center_y - r_pixel,
                       center_x + r_pixel, center_y + r_pixel,
                       outline='blue', width=1, dash=(5, 3))


def draw_all():
    """Отрисовка окружности"""
    draw_grid()

    xc = int(xc_entry.get())
    yc = int(yc_entry.get())
    radius = int(radius_entry.get())

    # Идеальная окружность
    draw_ideal_circle(xc, yc, radius)

    # Алгоритм Брезенхема для окружности
    pixels = bresenham_circle(xc, yc, radius)

    # Рисуем точки
    for x, y in pixels:
        draw_point(x, y, 'red', size=7)

    # Отмечаем центр
    draw_point(xc, yc, 'green', size=10)


# Создание окна
root = Tk()
root.title("Алгоритм Брезенхема - окружность")
root.geometry("750x700")

# Панель ввода
frame = Frame(root)
frame.pack(pady=10)

Label(frame, text="Центр X:", font=("Arial", 10)).grid(row=0, column=0, padx=5)
xc_entry = Entry(frame, width=5)
xc_entry.grid(row=0, column=1)
xc_entry.insert(0, "10")

Label(frame, text="Центр Y:", font=("Arial", 10)).grid(row=0, column=2, padx=5)
yc_entry = Entry(frame, width=5)
yc_entry.grid(row=0, column=3)
yc_entry.insert(0, "7")

Label(frame, text="Радиус:", font=("Arial", 10)).grid(row=0, column=4, padx=5)
radius_entry = Entry(frame, width=5)
radius_entry.grid(row=0, column=5)
radius_entry.insert(0, "5")

Button(frame, text="Нарисовать", command=draw_all, bg='lightblue', width=10).grid(row=0, column=6, padx=10)
# Холст
canvas = Canvas(root, width=700, height=550, bg='white')
canvas.pack()

# Рисуем начальную сетку
draw_grid()

root.mainloop()