"""
Prueba Tecnica 'Constante de Kaprekar'

"""

def verify_number(numbers):
    numbers_list = [int(c) for c in str(numbers)]

    new_list = []

    index_number = 0

    while index_number < len(numbers_list):
        for i in numbers_list:
            if numbers_list[index_number] != i:
                pass
            else:
                new_list.append(i)
                index_number += 1

    count = 0

    mal = True

    for i in range(0, len(new_list)):
        for j in new_list:
            if new_list[i] == j:
                count += 1
            # print(f"[{i}, {j}]")

        if count >= 2:
            mal = False 
        count = 0

    return mal 

def sort_high(number):
    numbers_list = [int(c) for c in str(number)]

    new_list = []

    for i in range(len(numbers_list)):
        minimo = min(numbers_list)

        new_list.append(minimo)
        numbers_list.remove(minimo)


    number_complete = ""

    for i in new_list:
        number_complete = number_complete + str(i)

    return int(number_complete)

def sort_low(number):
    numbers_list = [int(c) for c in str(number)]

    new_list = []

    for i in range(len(numbers_list)):
        minimo = max(numbers_list)

        new_list.append(minimo)
        numbers_list.remove(minimo)

    number_complete = ""

    for i in new_list:
        number_complete = number_complete + str(i)

    return int(number_complete)

def main():
    user = input("Introduce Tu Numero: ")

    if verify_number(user) == False:
        print("ERROR")
        exit()

    high = sort_high(user)

    low = sort_low(user)

    result = 0

    while True:

        result = low - high

        print(f"{low} - {high}:\n      {result}\n")

        if result != 6174:

            high = sort_high(str(result))

            low = sort_low(str(result))

        else:
            break


if __name__ == "__main__":
    main()
