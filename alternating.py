# çift indeksler büyük tek indeksler küçük olacak

def alternating(string):
    new_string = " "
    for st_index in range(len(string)):
        if st_index % 2 == 0:
            new_string += string[st_index].upper()
        else:
            new_string += string[st_index].lower()
    print(new_string)


alternating("zEhrau")

# enumerate ile yazımı

def alternating_with_enumerate(string):
    new_string = " "
    for i, letter in enumerate(string):
        if i % 2 == 0:
            new_string += letter.upper()
        else:
            new_string += letter.lower()
    print(new_string)

alternating_with_enumerate("zehra ustaoglu")