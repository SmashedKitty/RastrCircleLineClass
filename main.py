from tkinter import *
import math

# Параметры сетки
CELL_SIZE = 30
OFFSET_X = 50
OFFSET_Y = 50
GRID_WIDTH = 20
GRID_HEIGHT = 15


def bresenham_line(x1, y1, x2, y2):
    """
    Алгоритм средней точки для отрезка (Midpoint Line Algorithm)
    """
    pixels = []

    x = x1
    y = y1

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    # Направление движения
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1




    # Если наклон > 1, меняем ролями x и y
    swapped = False
    if dy > dx:
        dx, dy = dy, dx
        swapped = True
        # Меняем направления
        sx, sy = sy, sx

    # Начальное значение переменной решения
    # d = 2*dy - dx  (умножено на 2 для целочисленности)
    d = 2 * dy - dx

    # Добавляем начальную точку
    pixels.append((x, y))

    # Основной цикл
    for i in range(dx):
        if d < 0:
            # Средняя точка ниже прямой → выбираем горизонтальный шаг
            if swapped:
                y += sy
            else:
                x += sx
            d = d + 2 * dy
        else:
            # Средняя точка выше или на прямой → выбираем диагональный шаг
            if swapped:
                x += sx
                y += sy
            else:
                x += sx
                y += sy
            d = d + 2 * dy - 2 * dx

        pixels.append((x, y))

    return pixels


def draw_grid():
    canvas.delete("all")
    width = OFFSET_X + GRID_WIDTH * CELL_SIZE
    height = OFFSET_Y + GRID_HEIGHT * CELL_SIZE

    # Вертикальные линии
    for i in range(GRID_WIDTH + 1):
        x = OFFSET_X + i * CELL_SIZE
        canvas.create_line(x, OFFSET_Y, x, height, fill='gray')

    # Горизонтальные линии
    for i in range(GRID_HEIGHT + 1):
        y = OFFSET_Y + i * CELL_SIZE
        canvas.create_line(OFFSET_X, y, width, y, fill='gray')
    # Граница
    canvas.create_rectangle(OFFSET_X, OFFSET_Y, width, height, outline='black', width=2)


def draw_point(x, y, color='black', size=6):

    # Координаты пересечения (узел сетки)
    point_x = OFFSET_X + x * CELL_SIZE
    point_y = OFFSET_Y + y * CELL_SIZE

    # Рисуем круг в центре пересечения
    r = size // 2
    canvas.create_oval(point_x - r, point_y - r,
                       point_x + r, point_y + r,
                       fill=color, outline=color)


def draw_ideal_line(x1, y1, x2, y2):
    """Рисует идеальную линию"""
    start_x = OFFSET_X + x1 * CELL_SIZE
    start_y = OFFSET_Y + y1 * CELL_SIZE
    end_x = OFFSET_X + x2 * CELL_SIZE
    end_y = OFFSET_Y + y2 * CELL_SIZE
    canvas.create_line(start_x, start_y, end_x, end_y,
                       fill='blue', width=1)


def draw_all():
    """Отрисовка отрезка"""
    draw_grid()

    x1 = int(x1_entry.get())
    y1 = int(y1_entry.get())
    x2 = int(x2_entry.get())
    y2 = int(y2_entry.get())

    # Идеальная линия
    draw_ideal_line(x1, y1, x2, y2)

    # Алгоритм Брезенхема
    pixels = bresenham_line(x1, y1, x2, y2)

    # Рисуем точки
    for x, y in pixels:
        draw_point(x, y, 'red', size=8)

    # Концевые точки
    draw_point(x1, y1, 'green', size=10)
    draw_point(x2, y2, 'green', size=10)

    # Информация
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)


# Создание окна
root = Tk()
root.geometry("750x650")

# Панель ввода
frame = Frame(root)
frame.pack(pady=10)

Label(frame, text="x1:", font=("Arial", 10)).grid(row=0, column=0, padx=2)
x1_entry = Entry(frame, width=5)
x1_entry.grid(row=0, column=1)
x1_entry.insert(0, "2")

Label(frame, text="y1:", font=("Arial", 10)).grid(row=0, column=2, padx=2)
y1_entry = Entry(frame, width=5)
y1_entry.grid(row=0, column=3)
y1_entry.insert(0, "2")

Label(frame, text="x2:", font=("Arial", 10)).grid(row=0, column=4, padx=2)
x2_entry = Entry(frame, width=5)
x2_entry.grid(row=0, column=5)
x2_entry.insert(0, "17")

Label(frame, text="y2:", font=("Arial", 10)).grid(row=0, column=6, padx=2)
y2_entry = Entry(frame, width=5)
y2_entry.grid(row=0, column=7)
y2_entry.insert(0, "12")

Button(frame, text="Нарисовать", command=draw_all, bg='lightblue', width=10).grid(row=0, column=8, padx=10)
# Холст
canvas = Canvas(root, width=700, height=550, bg='white')
canvas.pack()


# Рисуем начальную сетку
draw_grid()

root.mainloop()