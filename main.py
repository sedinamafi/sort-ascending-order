import numpy as np
data_type = [('name', 'S15'), ('class', int), ('height', float)]
students_detials = [('James', 5, 48.5), ('Nail', 6, 52.5), ('paul', 5, 42.10), ('Pit', 5, 40.11)]
# create a structed array
students = np.array(students_detials, dtype=data_type)
print("Original array:")
print(students)
print("Sort by height")
print(np.sort(students, order='height'))