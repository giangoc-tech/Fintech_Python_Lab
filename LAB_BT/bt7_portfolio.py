
# Phan tich danh muc co phieu

# Danh muc dau tu
portfolio = {
    "FPT": 2000,
    "MWG": 3500,
    "HPG": 10000
}

# Bang gia thi truong
market_prices = {
    "FPT": 135000,
    "MWG": 52000,
    "HPG": 28500
}

# Tinh tong gia tri danh muc
tong_gia_tri = 0
ma_lon_nhat = ""
gia_tri_lon_nhat = 0

for ma, so_luong in portfolio.items():
    gia = market_prices[ma]
    gia_tri = so_luong * gia

    tong_gia_tri += gia_tri

    print(f"{ma}: {so_luong:,} x {gia:,} = {gia_tri:,} VNĐ")

    # Tim ma co gia tri lon nhat
    if gia_tri > gia_tri_lon_nhat:
        gia_tri_lon_nhat = gia_tri
        ma_lon_nhat = ma

# In ket qua
print("-" * 40)
print(f"Tong gia tri danh muc: {tong_gia_tri:,} VNĐ")
print(f"Ma co phieu lon nhat: {ma_lon_nhat}")
print(f"Gia tri: {gia_tri_lon_nhat:,} VNĐ")
