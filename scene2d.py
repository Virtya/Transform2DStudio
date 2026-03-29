class Scene2D:
    def __init__(self, camera, models):
        self.camera = camera
        self.models = models

    def render(self, canvas):
        canvas.clear()
        self.camera.draw_axes(canvas)
        for model in self.models:
            for edge in model.get_edges():
                v1, v2 = edge
                sx1, sy1 = self.camera.world_to_screen(v1[0], v1[1])
                sx2, sy2 = self.camera.world_to_screen(v2[0], v2[1])
                canvas.draw_line(sx1, sy1, sx2, sy2)
