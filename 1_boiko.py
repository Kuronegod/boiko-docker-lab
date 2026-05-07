def main():
    arr = [3, 9, 11, 12, 13, 123, 2, 0, 6, 6, 3, 2, 1, 1, 9, 7]
    print(f"Масив {len(arr)} елементів:")
    print(" ".join(map(str, arr)))
    
    try:
        inp = input("Введіть 2 номера елементів масиву: ")
        start, end = map(int, inp.split())
    except ValueError:
        print("Помилка: потрібно ввести два цілих числа через пробіл.")
        return

    if start > end:
        start, end = end, start

    sub_array = arr[start:end + 1]
    
    print(f"Масив {len(sub_array)} елементів:")
    print(" ".join(map(str, sub_array)))
    
    is_descending = True
    for i in range(len(sub_array) - 1):
        if sub_array[i] < sub_array[i + 1]:
            is_descending = False
            break
            
    if is_descending:
        print("впорядковано по спаданню")
    else:
        print("не впорядковано по спаданню")

if __name__ == "__main__":
    main()