for x in range(32):
    x = ("0" if x < 10 else "") + str(x)
    first_digit = int(str(x)[0])
    second_digit = int(str(x)[1])

    print(f"{bin(int(x))[2:].zfill(5)} {bin(first_digit)[2:].zfill(2)}{bin(second_digit)[2:].zfill(4)}")
