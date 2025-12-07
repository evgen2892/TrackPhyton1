numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# TODO заменить значение пропущенного элемента средним арифметическим
missing_indexes = numbers.index(None)

total = sum(x for x in numbers if x is not None)

count = len(numbers)

average = total / count

numbers[missing_indexes] = average

print("Измененный список:", numbers)
