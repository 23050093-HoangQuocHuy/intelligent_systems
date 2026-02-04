# Bài 2 – Gợi ý công suất điều hoà đơn giản
# Mục tiêu: ôn nhiều biến, tính toán đơn giản, điều kiện.
# Yêu cầu:

# Viết chương trình Python:
# 1. Nhập từ bàn phím:
# T_in (nhiệt độ trong phòng)
# T_out (nhiệt độ ngoài trời)
# n_people (số người trong phòng)

# 2. Tính “khuyến nghị công suất điều hoà” dưới dạng phần trăm 0–100 (chỉ là mô hình giả lập, SV tự định nghĩa quy tắc đơn giản, ví dụ):
# Bắt đầu từ 30%.
# Nếu T_out > 35 thì +20%.
# Nếu n_people > 30 thì +20%.
# Nếu T_in > 28 thì +20%.
# Giới hạn tối đa 100%.

# In ra màn hình:
# Nhiệt độ trong, ngoài.
# Số người.
# Công suất đề nghị (0–100%).

# Gợi ý:
# Dùng kiểu int cho n_people, float cho nhiệt độ.
# Sử dụng toán tử so sánh, toán tử cộng.
# Lưu file: bai2_congsuat_ac.py.
# ==========================

# Nhập dữ liệu
T_in = float(input("Nhiệt độ trong phòng (°C): "))
T_out = float(input("Nhiệt độ ngoài trời (°C): "))
n_people = int(input("Số người trong phòng: "))

# Công suất cơ bản
power = 30

# Quy tắc tăng công suất
if T_out > 35:
    power += 20

if n_people > 30:
    power += 20

if T_in > 28:
    power += 20

# Giới hạn tối đa 100%
power = min(power, 100)

# In kết quả
print("\n===== KẾT QUẢ =====")
print("Nhiệt độ trong:", T_in, "°C")
print("Nhiệt độ ngoài:", T_out, "°C")
print("Số người:", n_people)
print("Công suất điều hòa đề nghị:", power, "%")