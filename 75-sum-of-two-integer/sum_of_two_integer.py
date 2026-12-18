def get_sum(a, b):
    mask = 0xFFFFFFFF
    # Limitamos ambos valores a 32 bits para manejar negativos en Python.
    a, b = a & mask, b & mask
    while b:
        acarreo = ((a & b) << 1) & mask
        a = (a ^ b) & mask
        b = acarreo
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)


if __name__ == "__main__":
    print(get_sum(3, 5))  # 8
    print(get_sum(-1, 1))  # 0
