def giai_thua(n):
    if n < 0:
        return None
    ket_qua = 1
    for i in range(1, n + 1):
        ket_qua *= i
    return ket_qua

so = int(input("Nhập một số nguyên: "))
print(f"Giai thừa của {so} là: {giai_thua(so)}")