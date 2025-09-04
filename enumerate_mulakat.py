# divide_students fonksiyonu : çift indexte yer alan öğrenciler bir listede
# tek indexte yer alan öğrenciler başka bir listede ama tek bir listede return



students = ["john", "mark", "venessa", "mariam"]

groups = [[], []]

def divide_students(students):
    for index, student in enumerate(students):
        if index % 2 == 0:
            groups[0].append(student)
        else:
            groups[1].append(student)
    return groups

st = divide_students(students)
print(st)
