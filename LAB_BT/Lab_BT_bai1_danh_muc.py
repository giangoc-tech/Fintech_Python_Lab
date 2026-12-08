# Bài 1: Thống kê giá cổ phiếu trong 1 tuần

# Khởi tạo danh sách giá cổ phiếu
gia_co_phieu = [28500, 29000, 28800, 29500, 30200]

# Tính giá cao nhất và thấp nhất
gia_cao_nhat = max(gia_co_phieu)
gia_thap_nhat = min(gia_co_phieu)

# Tính giá trung bình
gia_trung_binh = sum(gia_co_phieu) / len(gia_co_phieu)

# In kết quả
print("=== THỐNG KÊ GIÁ CỔ PHIẾU TRONG TUẦN ===")
print(f"Danh sách giá: {gia_co_phieu}")
print(f"Giá cao nhất: {gia_cao_nhat:,} VNĐ")
print(f"Giá thấp nhất: {gia_thap_nhat:,} VNĐ")
print(f"Giá trung bình: {gia_trung_binh:,.0f} VNĐ")