import tkinter as tk


class Canvas2D:
    def __init__(self, width, height, camera):
        self.root = tk.Tk()
        self.canvas = tk.Canvas(self.root, width=width, height=height, bg="black")
        self.canvas.pack()
        self.root.bind("<KeyPress>", self.key_press)  # События нажатия клавиш
        self.root.bind("<Button-1>", self.mouse_down)  # Нажатие ЛКМ (начало перетаскивания)
        self.root.bind("<B1-Motion>", self.mouse_drag)  # Движение мыши при зажатой кнопке
        self.root.bind("<ButtonRelease-1>", self.mouse_up)  # Окончание перетаскивания
        self.root.bind("<MouseWheel>", self.mouse_wheel)  # Обработчик для колеса мыши
        self.root.bind("<Configure>", self.on_resize) # Изменение размера окна

        self.camera = camera

        self.transform_callback = None

    def set_key_callback(self, callback):
        """Привязывает callback для обработки клавиш"""
        self.transform_callback = callback

    def key_press(self, event):
        if self.transform_callback:
            self.transform_callback(event)

    def draw_line(self, x1, y1, x2, y2, color="white"):
        self.canvas.create_line(x1, y1, x2, y2, fill=color)

    def draw_text(self, x, y, text, color="white"):
        self.canvas.create_text(x, y, text=text, fill=color)

    def clear(self):
        self.canvas.delete("all")

    def mainloop(self):
        self.root.mainloop()

    def mouse_down(self, event):
        self.camera.start_drag(event)

    def mouse_drag(self, event):
        self.camera.drag(event)

    def mouse_up(self, event):
        self.camera.stop_drag(event)

    def mouse_wheel(self, event):
        """Обработка события прокрутки мыши для масштабирования."""
        scale_factor = 0.9 if event.delta > 0 else 1.1
        self.camera.zoom(scale_factor, event.x, event.y)

    def on_resize(self, event):
        self.camera.resize(event.width, event.height)
