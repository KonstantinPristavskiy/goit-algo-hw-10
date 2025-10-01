import matplotlib.pyplot as plt
import numpy as np
import random
import scipy.integrate as spi

# Визначення функції та межі інтегрування
def f(x):
    return x ** 2

a = 0  # Нижня межа
b = 2  # Верхня межа

# --- Розрахунок інтеграла методом Монте-Карло ---
num_points = 100000

# Знаходимо максимальне значення функції на інтервалі [a, b]
x_for_max = np.linspace(a, b, 1000)
y_for_max = f(x_for_max)
max_y = max(y_for_max)

points_under_curve = 0
x_points_under = []
y_points_under = []
x_points_over = []
y_points_over = []

for _ in range(num_points):
    x_rand = random.uniform(a, b)
    y_rand = random.uniform(0, max_y)
    if y_rand <= f(x_rand):
        points_under_curve += 1
        x_points_under.append(x_rand)
        y_points_under.append(y_rand)
    else:
        x_points_over.append(x_rand)
        y_points_over.append(y_rand)

bounding_box_area = (b - a) * max_y
integral_mc = (points_under_curve / num_points) * bounding_box_area

# --- Розрахунок інтеграла за допомогою функції quad ---
integral_quad, error_quad = spi.quad(f, a, b)

print(f"Значення інтеграла методом Монте-Карло: {integral_mc}")
print(f"Значення інтеграла за допомогою scipy.quad: {integral_quad} (похибка: {error_quad})")
print(f"Різниця: {abs(integral_mc - integral_quad)}")


# --- Візуалізація ---
x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()

ax.plot(x, y, 'r', linewidth=2, label='f(x) = x^2')

# Заповнення області під кривою
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

# Відображення випадкових точок
ax.scatter(x_points_under, y_points_under, color='green', s=1, label='Точки під кривою')
ax.scatter(x_points_over, y_points_over, color='blue', s=1, label='Точки над кривою')


# Налаштування графіка
ax.set_xlim([a - 0.5, b + 0.5])
ax.set_ylim([0, max_y + 0.5])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')

# Додавання меж інтегрування та назви графіка
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title(f'Інтегрування f(x) = x^2 від {a} до {b} методом Монте-Карло')
plt.grid(True)
plt.legend()
plt.show()
