import numpy as np
import tkinter as tk

from matrix import Matrix
from camera2d import Camera2D
from canvas2d import Canvas2D
from model2d import Model2D
from scene2d import Scene2D

# Фиксированные индексы вершин ребра
fixed_edge_indices = None


def on_key_press(event):
    global fixed_edge_indices

    if event.keysym == "Left":
        model.apply_transformation(Matrix.translation(-0.1, 0), False)
    elif event.keysym == "Right":
        model.apply_transformation(Matrix.translation(0.1, 0), False)
    elif event.keysym == "Up":
        model.apply_transformation(Matrix.translation(0, 0.1), False)
    elif event.keysym == "Down":
        model.apply_transformation(Matrix.translation(0, -0.1), False)
    elif event.keysym == "q":
        model.apply_transformation(Matrix.rotation(np.pi / 18), True)
    elif event.keysym == "e":
        model.apply_transformation(Matrix.rotation(-np.pi / 18), True)
    elif event.keysym == "w":
        model.apply_transformation(Matrix.scale(1.1, 1.1), True)
    elif event.keysym == "s":
        model.apply_transformation(Matrix.scale(0.9, 0.9), True)
    elif event.keysym == "r":  # Сброс к исходному состоянию
        model.reset()
        fixed_edge_indices = None
    # Составное преобразование: поворот влево на 10 градусов + перенос влево
    elif event.keysym == "a":
        model.apply_transformation(
            Matrix.compose_transformations(Matrix.translation(-0.1, 0), Matrix.rotation(np.pi / 18)),
            True
        )
    # Составное преобразование: поворот вправо на 10 градусов + перенос вправо
    elif event.keysym == "d":
        model.apply_transformation(
            Matrix.compose_transformations(Matrix.translation(0.1, 0), Matrix.rotation(-np.pi / 18)),
            True
        )
    # Преобразование отражения относительно осей
    elif event.keysym == "z":
        model.apply_transformation(Matrix.reflection_x(), False)
    elif event.keysym == "x":
        model.apply_transformation(Matrix.reflection_y(), False)
    elif event.keysym == "v":
        model.apply_transformation(Matrix.reflection_line(-0.5, -0.5, 0.5, 0.5), False)
    elif event.keysym == "b":
        model.apply_transformation(Matrix.reflection_line(-0.5, -0.5, -0.5, 0.5), False)
    # elif event.keysym == "t":
    #     model.apply_transformation(Matrix.rotation_radians_affine(np.pi / 18), True)
    # elif event.keysym == "y":
    #     model.apply_transformation(Matrix.rotation_radians_affine(-np.pi / 18), True)
    elif event.keysym == "c":
        # if fixed_edge_indices is None:
        #     # Выбираем ребро и фиксируем его индексы (в нашем случае - нижнее)
        #     edges = model.edges  # Индексы всех ребер
        #     vertices = model.transformed_vertices()  # Текущие координаты вершин
        #     bottom_edge_indices = min(edges, key=lambda edge: (vertices[edge[0], 1], vertices[edge[1], 1]))
        #     fixed_edge_indices = bottom_edge_indices  # Сохраняем индексы ребра

        fixed_edge_indices = [0, 1]
        v1_index, v2_index = fixed_edge_indices
        vertices = model.transformed_vertices()
        v1, v2 = vertices[v1_index], vertices[v2_index]

        model.apply_transformation(Matrix.reflection_line(v1[0], v1[1], v2[0], v2[1]), False)


def main_loop():
    try:
        while True:
            scene.render(canvas)
            canvas.root.update_idletasks()
            canvas.root.update()
    except tk.TclError:
        print("Программа завершена")


camera = Camera2D(-1, 1, -1, 1, 1920, 1080)
canvas = Canvas2D(1920, 1080, camera)

vertices = [
    [-0.5, -0.5, 1], [0.5, -0.5, 1], [0.5, 0.5, 1], [-0.5, 0.5, 1]
]

edges = [
    [0, 1], [1, 2], [2, 3], [3, 0]
]

model = Model2D(vertices, edges)
scene = Scene2D(camera, [model])

canvas.set_key_callback(on_key_press)

main_loop()
