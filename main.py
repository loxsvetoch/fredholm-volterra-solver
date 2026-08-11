from methods import *
from UI import Ui_MainWindow
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

import numpy as np
import sys

class MplCanvas(FigureCanvas):

    def __init__(self, parent=None, width=5, height=4, dpi=100):
        fig, self.axes = plt.subplots(figsize=(width, height), dpi=dpi)
        super(MplCanvas, self).__init__(fig)
class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle('NIR solver')
        self.ui.comboBox.activated.connect(self.select_method)
        self.ui.pushButton.clicked.connect(self.solve_equation)
        self.canvas = MplCanvas(self, width=11, height=4, dpi=100)
        self.ui.frame_2.layout = QVBoxLayout()
        self.ui.frame_2.layout.addWidget(self.canvas)
        self.ui.frame_2.setLayout(self.ui.frame_2.layout)

    def select_method(self):
        method = self.ui.comboBox.currentText()
        self.ui.lineEdit.setText("2")
        self.ui.lineEdit_2.setText("3")
        self.ui.lineEdit_3.setText("4")
        self.ui.lineEdit_4.setText("2*(x**2 + s**2)")
        self.ui.lineEdit_5.setText("6*x + 1")

    def solve_equation(self):
        try:
            lambda_ = float(self.ui.lineEdit.text())
            a = float(self.ui.lineEdit_2.text())
            b = float(self.ui.lineEdit_3.text())
            k_expr = self.ui.lineEdit_4.text()
            f_expr = self.ui.lineEdit_5.text()
            n = 2

            # Преобразуем строки выражений в функции
            k_func = lambda x, s: eval(k_expr)
            f_func = lambda x: eval(f_expr)

            method = self.ui.comboBox.currentText()
            if method == "Метод Фредгольма":
                x_values, y_values, f_values, A_matrix, b_vec, steps = solve_fredholm(lambda_, a, b, n, k_func, f_func)
                self.display_fredholm_results(x_values, y_values, f_values, A_matrix, b_vec, steps)
            elif method == "Метод Вольтерра":
                x_values, y_values, f_values, A_matrix, b_vec, steps = solve_volterra(lambda_, a, b, n, k_func, f_func)
                self.display_volterra_results(x_values, y_values, f_values, A_matrix, b_vec, steps)

            self.plot_results(x_values, y_values)
        except:
            self.ui.textBrowser.clear( )
            self.ui.textBrowser.append("Ошибка")

    def display_fredholm_results(self, x_values, y_values, f_values, A_matrix, b_vec, steps):
        self.ui.textBrowser.clear()
        for step in steps:
            self.ui.textBrowser.append(step)
        
        self.ui.textBrowser.append(f"Точки разбиения: x = {x_values}")
        self.ui.textBrowser.append(f"Значения функции f в точках разбиения: f_values = {f_values}")

        self.ui.textBrowser.append("Система уравнений:")
        for i, row in enumerate(A_matrix):
            equation = " + ".join([f"{A_matrix[i, j]:.2f}*y{j}" for j in range(len(row))])
            self.ui.textBrowser.append(f"{equation} = {b_vec[i]:.2f}")

        self.ui.textBrowser.append("Решение системы уравнений:")
        for i, yi in enumerate(y_values):
            self.ui.textBrowser.append(f"y{i} = {yi:.4f}")

    def display_volterra_results(self, x_values, y_values, f_values, A_matrix, b_vec, steps):
        self.ui.textBrowser.clear()
        for step in steps:
            self.ui.textBrowser.append(step)

        self.ui.textBrowser.append("Метод Вольтерра:\n")
        for i, yi in enumerate(y_values):
            self.ui.textBrowser.append(f"y{i} = {yi:.4f}")

    def plot_results(self, x_values, y_values):
        self.canvas.axes.clear()
        
        # Создание графика
        self.canvas.axes.plot(x_values, y_values, 'r-', label='Решение y(x)', linewidth=2)

        # Настройка подписей осей
        self.canvas.axes.set_xlabel('x', fontsize=12)
        self.canvas.axes.set_ylabel('y', fontsize=12)
        
        # Настройка заголовка графика
        self.canvas.axes.set_title('График решения уравнения', fontsize=14)

        # Добавление сетки
        self.canvas.axes.grid(True)

        # Добавление легенды
        self.canvas.axes.legend(loc='best')

        # Аннотирование точек на графике
        for i, (x, y) in enumerate(zip(x_values, y_values)):
            self.canvas.axes.annotate(f'({x:.2f}, {y:.2f})', (x, y), textcoords="offset points", xytext=(0,10), ha='center')

        # Перерисовка графика
        self.canvas.draw()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
