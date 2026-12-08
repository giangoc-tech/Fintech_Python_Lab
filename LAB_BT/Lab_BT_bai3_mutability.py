# Bài 3: Tính đường trung bình động SMA 3 ngày

# Khởi tạo danh sách giá cổ phiếu
tcb_prices = [22500, 23000, 22800, 23500, 24000, 23800, 24500]

# Lấy 3 phiên gần nhất
latest_3_days = tcb_prices[-3:]

# Tính giá cao nhất, thấp nhất và trung bình
gia_cao_nhat = max(latest_3_days)
gia_thap_nhat = min(latest_3_days)
sma = sum(latest_3_days) / len(latest_3_days)

# In kết quả 3 phiên gần nhất
print("=== THỐNG KÊ 3 PHIÊN GẦN NHẤT ===")
print(f"Dữ liệu: {latest_3_days}")
print(f"Giá cao nhất: {gia_cao_nhat:,} VNĐ")
print(f"Giá thấp nhất: {gia_thap_nhat:,} VNĐ")
print(f"SMA 3 ngày: {sma:,.2f} VNĐ")

# Tính SMA 3 cuốn chiếu
print("\n=== TÍNH SMA 3 CUỐN CHIẾU ===")

for i in range(2, len(tcb_prices)):
    # Lấy 3 phiên liên tiếp
    mang_3_ngay = tcb_prices[i-2:i+1]

    # Tính trung bình
    sma = sum(mang_3_ngay) / len(mang_3_ngay)

    # In kết quả
    print(f"Phiên {i+1}: {mang_3_ngay} -> SMA = {sma:,.2f} VNĐ")