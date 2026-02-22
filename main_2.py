import numpy as np

B = np.random.randint(1, 10, (2, 3, 4))
print("Оригінальний тривимірний масив B:", B)


B_reshaped = B.reshape(6, 4)
print("Масив після зміни форми (6x4):\n", B_reshaped)


B_flattened = B_reshaped.flatten()
print("Одновимірний масив:", B_flattened)
