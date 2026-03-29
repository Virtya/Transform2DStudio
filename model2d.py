import numpy as np


class Model2D:
    def __init__(self, vertices, edges):
        self.original_vertices = np.array(vertices)  # Исходные вершины
        self.vertices = np.array(vertices)
        self.edges = np.array(edges)
        self.transform_matrix = np.eye(3)

    @property
    def center(self):
        # Вычисление центра как среднего арифметического координат вершин
        transformed_vertices = self.transformed_vertices()  # Преобразованные вершины
        x_coords = transformed_vertices[:, 0]
        y_coords = transformed_vertices[:, 1]
        return np.mean(x_coords), np.mean(y_coords)

    def apply_transformation(self, matrix, is_rotate_or_scale):
        if is_rotate_or_scale:
            # Перенос модели в начало координат (обратный трансформ от центра модели)
            translation_to_origin = np.eye(3)
            translation_to_origin[0, 2] = -self.center[0]
            translation_to_origin[1, 2] = -self.center[1]

            # Перенос обратно после вращения
            translation_back = np.eye(3)
            translation_back[0, 2] = self.center[0]
            translation_back[1, 2] = self.center[1]

            self.transform_matrix = translation_back @ matrix @ translation_to_origin @ self.transform_matrix
        else:
            self.transform_matrix = matrix @ self.transform_matrix

    def transformed_vertices(self):
        return (self.transform_matrix @ self.vertices.T).T

    def get_edges(self):
        return [(self.transformed_vertices()[e[0]], self.transformed_vertices()[e[1]]) for e in self.edges]

    def reset(self):
        self.transform_matrix = np.eye(3)
        self.vertices = self.original_vertices.copy()
