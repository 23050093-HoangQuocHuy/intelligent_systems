# Bài 1 – Phân loại nhiệt độ phòng (if/elif/else)
# Mục tiêu: ôn input, ép kiểu, điều kiện if/else, in kết quả.
# Yêu cầu:
# Viết chương trình Python:
# 1. Hỏi người dùng nhập nhiệt độ trong phòng (°C), ví dụ:
# Nhap nhiet do trong phong (do C):
# 2. Chuyển input sang dạng số thực (float).
# 3. Dựa vào giá trị nhiệt độ, in ra một trong các thông báo (nhóm tự chọn ngưỡng, ví dụ):
# < 22: “Lạnh”.
# Từ 22 đến < 27: “Vừa”.
# >= 27: “Nóng”.

# Gợi ý cấu trúc:
# Dùng if, elif, else.
# Dùng print() để in kết quả.
# Lưu file: bai1_nhietdo.py.
# ===========================

# Nhập nhiệt độ
temp = float(input("Nhap nhiet do trong phong (do C): "))

# Phân loại
if temp < 22:
    print("Lạnh")
elif 22 <= temp < 27:
    print("Bình thường")
else:
    print("Nóng")
