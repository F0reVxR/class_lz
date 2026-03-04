# Импортируем необходимые модули
from Octagon import Octagon

# Даём пользователю задать ребро октагона и сам объект с этим ребром
side = input('Введите длину ребра правильного восьмиугольника: ')
oct = Octagon(side)

# Прописываем мейн-функцию, вызывающую все наши методы
def main():

    oct.inscribed()
    oct.circumscribed()
    oct.info()
    oct.draw()

if __name__ == '__main__':
    main()