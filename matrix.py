import numpy as np


class Matrix:
    @staticmethod
    def translation(dx, dy):
        return np.array([[1, 0, dx],
                         [0, 1, dy],
                         [0, 0, 1]])

    @staticmethod
    def scale(sx, sy):
        return np.array([[sx, 0, 0],
                         [0, sy, 0],
                         [0, 0, 1]])

    @staticmethod
    def rotation(theta):
        cos_t = np.cos(theta)
        sin_t = np.sin(theta)
        return np.array([[cos_t, -sin_t, 0],
                         [sin_t, cos_t, 0],
                         [0, 0, 1]])

    @staticmethod
    def rotation_cos_sin(cos, sin):
        return np.array([[cos, -sin, 0],
                         [sin, cos, 0],
                         [0, 0, 1]])

    # @staticmethod
    # def rotation_radians_affine(radians):
    #     theta_squared = radians ** 2
    #     return np.array([
    #         [1 - (theta_squared / 2), -radians, 0],
    #         [radians, 1 - (theta_squared / 2), 0],
    #         [0, 0, 1]
    #     ])

    """Зеркальное отражение"""
    @staticmethod
    def reflection_x():
        return np.array([[1, 0, 0],
                         [0, -1, 0],
                         [0, 0, 1]])

    @staticmethod
    def reflection_y():
        return np.array([[-1, 0, 0],
                         [0, 1, 0],
                         [0, 0, 1]])

    @staticmethod
    def reflection_line(x1, y1, x2, y2):
        dx, dy = x2 - x1, y2 - y1
        length = np.sqrt(dx ** 2 + dy ** 2)
        cos_theta = dx / length
        sin_theta = dy / length

        undo_translation = Matrix.translation(x1, y1)
        rotate_to_x = Matrix.rotation_cos_sin(cos_theta, sin_theta)
        reflection_x = Matrix.reflection_x()
        rotate_back = Matrix.rotation_cos_sin(cos_theta, -sin_theta)
        translate_to_origin = Matrix.translation(-x1, -y1)

        return Matrix.compose_transformations(
            undo_translation,
            rotate_to_x,
            reflection_x,
            rotate_back,
            translate_to_origin
        )

    @staticmethod
    def compose_transformations(*matrices):
        result = np.eye(3)
        for matrix in matrices:
            result = result @ matrix
        return result
