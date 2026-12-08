# Bài 2: Quản lý hồ sơ cổ phiếu

# Khởi tạo danh sách đa kiểu
stock_profile = ["FPT", "Công ty Cổ phần FPT", 135500.0, 2500000, True]

# Lấy thông tin bằng Indexing
ma_cp = stock_profile[0]
ten_cty = stock_profile[1]
gia_cp = stock_profile[2]
khoi_luong = stock_profile[3]
margin = stock_profile[4]

# Kiểm tra trạng thái Margin
if margin == True:
    trang_thai = "Có hỗ trợ"
else:
    trang_thai = "Không hỗ trợ"

# In kết quả
print("=== HỒ SƠ CHI TIẾT MÃ CỔ PHIẾU ===")
print(f"Mã cổ phiếu: {ma_cp} (Kiểu: {type(ma_cp).__name__})")
print(f"Tên công ty: {ten_cty} (Kiểu: {type(ten_cty).__name__})")
print(f"Giá hiện tại: {gia_cp:,.0f} VNĐ (Kiểu: {type(gia_cp).__name__})")
print(f"Khối lượng: {khoi_luong:,} CP (Kiểu: {type(khoi_luong).__name__})")
print(f"Vay Margin: {trang_thai} (Kiểu: {type(margin).__name__})")