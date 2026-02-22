import numpy as np

C = np.random.randint(1, 10, (3, 3, 3))
print("Оригінальний масив C:", C)


sum_axis0 = np.sum(C, axis=0)
print("Сума по осі 0 (результат 3x3):", sum_axis0)


sum_axis1 = np.sum(C, axis=1)
print("Сума по осі 1 (результат 3x3):", sum_axis1)


total_sum = np.sum(C)
print("Загальна сума елементів масиву:", total_sum)