class Camera2D:
    def __init__(self, L, R, B, T, W, H):
        self.L, self.R, self.B, self.T = L, R, B, T
        self.W, self.H = W, H
        self.is_dragging = False
        self.last_mouse_x = None
        self.last_mouse_y = None

    """Преобразование мировых координат в координаты экрана"""
    def world_to_screen(self, x, y):
        sx = (x - self.L) / (self.R - self.L) * self.W
        sy = self.H - (y - self.B) / (self.T - self.B) * self.H
        return int(sx), int(sy)

    """Преобразование координат экрана в мировые координаты"""
    def screen_to_world(self, screen_x, screen_y):
        world_x = self.L + (screen_x / self.W) * (self.R - self.L)
        world_y = self.B + (1 - screen_y / self.H) * (self.T - self.B)
        return world_x, world_y

    def move(self, dx, dy):
        self.L += dx
        self.R += dx
        self.B += dy
        self.T += dy

    def start_drag(self, event):
        self.is_dragging = True
        self.last_mouse_x = event.x
        self.last_mouse_y = event.y

    def drag(self, event):
        if self.is_dragging:
            dx = (self.last_mouse_x - event.x) / self.W * (self.R - self.L)
            dy = (event.y - self.last_mouse_y) / self.H * (self.T - self.B)
            self.move(dx, dy)
            self.last_mouse_x = event.x
            self.last_mouse_y = event.y

    def stop_drag(self, event):
        self.is_dragging = False

    """Масштабирование с учетом позиции курсора мыши."""
    def zoom(self, scale_factor, mouse_x, mouse_y):
        world_x, world_y = self.screen_to_world(mouse_x, mouse_y)

        width = self.R - self.L
        height = self.T - self.B

        # Новый размер области после масштабирования
        new_width = width * scale_factor
        new_height = height * scale_factor

        # Обновление горизонтальных границ (с учетом текущего масштаба камеры)
        self.L = world_x - (world_x - self.L) * (new_width / width)
        self.R = world_x + (self.R - world_x) * (new_width / width)

        # Обновление вертикальных границ
        self.B = world_y - (world_y - self.B) * (new_height / height)
        self.T = world_y + (self.T - world_y) * (new_height / height)

    def resize(self, width, height):
        self.W, self.H = width, height

    def draw_axes(self, canvas):
        tick_length = 5  # Длина черточек на осях
        tick_interval = 0.5  # Интервал между черточками в мировых координатах

        # Оси X и Y будут отрисовываться в координатах экрана
        screen_origin_x, screen_origin_y = self.world_to_screen(0, 0)

        # Рисуем ось X
        canvas.draw_line(0, screen_origin_y, self.W, screen_origin_y, color="red")

        # Добавляем черточки и числа на ось X
        x = self.L - self.L % tick_interval
        while x <= self.R:
            screen_x, _ = self.world_to_screen(x, 0)
            canvas.draw_line(screen_x, screen_origin_y - tick_length, screen_x, screen_origin_y + tick_length, color="white")
            canvas.draw_text(screen_x, screen_origin_y + tick_length + 10, f"{x:.1f}", color="white")
            x += tick_interval

        # Рисуем ось Y
        canvas.draw_line(screen_origin_x, 0, screen_origin_x, self.H, color="red")

        # Добавляем черточки и числа на ось Y
        y = self.B - self.B % tick_interval
        while y <= self.T:
            _, screen_y = self.world_to_screen(0, y)
            canvas.draw_line(screen_origin_x - tick_length, screen_y, screen_origin_x + tick_length, screen_y, color="white")
            if y != 0:  # Не рисуем 0 дважды
                canvas.draw_text(screen_origin_x + tick_length + 10, screen_y, f"{y:.1f}", color="white")
            y += tick_interval
