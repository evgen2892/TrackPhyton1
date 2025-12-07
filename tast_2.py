# TODO Найдите количество книг, которое можно разместить на дискете

disk_size_mb = 1.44
kb_in_mb = 1024
bytes_in_kb = 1024

pages_per_book = 100
lines_per_page = 50
chars_per_line = 25
bytes_per_char = 4

# объем дискеты в байтах
disk_size_bytes = disk_size_mb * kb_in_mb * bytes_in_kb

# объем одной книги в байтах
book_size_bytes = pages_per_book * lines_per_page * chars_per_line * bytes_per_char

# количество книг (целое число)
books_count = int(disk_size_bytes // book_size_bytes)

print("Количество книг, помещающихся на дискету:", books_count)

