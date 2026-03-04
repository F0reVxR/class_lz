# Импортируем необходимые модули
import math
import matplotlib.pyplot as plt
import matplotlib.patches as pltpt

# Создаём класс октагонов (Правильных воьмиугольников)
class Octagon:
    # Прописываем конструктор
    def __init__(self, side):

        self.side = float(side)
        self.K = 1 + 2 ** (1/2)
    # Прописываем метод, вычисляющий и выводящий радиус и площадь вписанной окружности
    def inscribed(self):

        r_inscribed = self.side * self.K * (1/2)
        area_inscribed = math.pi * (r_inscribed ** 2)
        print(f'Радиус вписанной окружности: {r_inscribed}, её площадь: {area_inscribed}')
    # Прописываем метод, вычисляющий и выводящий радиус и площадь описанной окружности
    def circumscribed(self):

        r_circumscribed = self.side * (self.K / (self.K - 1)) ** (1/2)
        area_circumscribed = math.pi * (r_circumscribed ** 2)
        print(f'Радиус описанной окружности: {r_circumscribed}, её площадь: {area_circumscribed}')
    # Прописываем метод, вычисляющий и выводящий радиус и площадь октагона
    def info(self):

        perimeter = 8 * self.side
        area_oct = 2 * (self.side ** 2) * self.K
        print(f'Периметр восьмиугольника {perimeter}, его площадь {area_oct}')
    # Прописываем метод, визуализирующий все фигуры
    def draw(self):

        # Задаём оси и снова вычисляем радиусы окружностей
        axes = plt.subplot()
        r_circum = self.side * self.K * (1/2)
        r_inscr = self.side * (self.K / (self.K - 1)) ** (1/2)

        # Задаём цвета и положения фигур в коорд. плоскости, а также их заливку
        inscr = plt.Circle((0, 0), r_circum, color = 'green', fill = False)
        oct = pltpt.RegularPolygon((0, 0), 8, radius = r_inscr, color = 'blue', fill = False)
        circum = plt.Circle((0, 0), r_inscr, color = 'magenta', fill = False)

        # Добавляем наши фигуры на график
        axes.add_patch(inscr)
        axes.add_patch(oct)
        axes.add_patch(circum)

        # Задаём cоотношение осей равным
        axes.set_aspect('equal')

        # Задаем название и пределы координат
        plt.title('Визуализация октагона и его вписанной/описанной окружностей')
        plt.xlim([-2 * self.side, 2 * self.side])
        plt.ylim([-2 * self.side, 2 * self.side])
        
        # Показываем график
        plt.show()
    # Прописываем деструктор
    def __del__(self):
        print('Сработал деструктор')