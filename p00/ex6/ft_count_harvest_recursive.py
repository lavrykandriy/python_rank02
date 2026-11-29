def ft_count_harvest_recursive():
    def ft_recursive(num: int):
        i = num
        if num > 1:
            num -= 1
            ft_recursive(num)
        print(f'Day {i}')
    num = int(input("Days until harvest: "))
    ft_recursive(num)
    print("Harvest time!")
