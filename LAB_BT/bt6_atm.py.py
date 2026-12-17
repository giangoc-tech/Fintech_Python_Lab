
# He thong rut tien ATM

atm_db = {
    "112233": {"pin": "1234", "balance": 5000000},
    "998877": {"pin": "0000", "balance": 150000}
}

# Nhap thong tin dang nhap
stk = input("Nhap so tai khoan: ")
pin = input("Nhap ma PIN: ")

# Kiem tra tai khoan va PIN
if stk not in atm_db:
    print("Loi: So tai khoan khong ton tai!")
elif pin != atm_db[stk]["pin"]:
    print("Loi: Ma PIN khong dung!")
else:
    print("Dang nhap thanh cong!")

    # Nhap so tien can rut
    tien_rut = int(input("Nhap so tien can rut: "))

    # Kiem tra dieu kien rut tien
    if tien_rut <= 0:
        print("So tien rut phai lon hon 0!")
    elif tien_rut % 50000 != 0:
        print("So tien rut phai la boi so cua 50.000!")
    elif tien_rut > atm_db[stk]["balance"]:
        print("So du khong du!")
    else:
        atm_db[stk]["balance"] -= tien_rut

        # In bien lai
        print("RUT TIEN THANH CONG!")
        print(f"So tien da rut: {tien_rut:,} VNĐ")
        print(f"So du con lai: {atm_db[stk]['balance']:,} VNĐ")
