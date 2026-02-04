# Bài 3 – Vòng lặp mô phỏng nhiều bước thời gian
# Mục tiêu: ôn for/while, danh sách, in log.

# Yêu cầu:
# Viết chương trình Python:

# 1. Giả sử có một buổi học kéo dài 5 bước thời gian (ví dụ 5 “chu kỳ” 10 phút).

# 2. Với mỗi bước, chương trình:
# Hỏi người dùng nhập:
# T_in (nhiệt độ trong phòng).
# n_people (số người hiện có).

# Dựa vào một quy tắc đơn giản (do nhóm tự nghĩ) để quyết định:
# “AC OFF”, “AC MEDIUM”, “AC HIGH”.

# In ra log dạng:
# Buoc 1: T_in=28.5, n_people=35, Quyết định=AC HIGH

# 3. Sau khi kết thúc 5 bước, in tổng kết ngắn (ví dụ: số lần bật AC HIGH, số lần OFF).

# Gợi ý:
# Có thể dùng for step in range(1, 6).
# Dùng biến đếm số lần “AC HIGH”, “AC OFF”…
# Lưu file: bai3_vonglap_hvac.py.
# ==========================

# Biến đếm
count_high = 0
count_medium = 0
count_off = 0

for step in range(1, 6):
    print(f"\n=== Buoc {step} ===")

    T_in = float(input("Nhiệt độ trong phòng (°C): "))
    n_people = int(input("Số người hiện có: "))

    # Quy tắc quyết định
    if T_in >= 30 or n_people >= 35:
        decision = "AC HIGH"
        count_high += 1
    elif 26 <= T_in < 30:
        decision = "AC MEDIUM"
        count_medium += 1
    else:
        decision = "AC OFF"
        count_off += 1

    # In log
    print(f"Bước {step}: T_in={T_in}, n_people={n_people}, Quyết định={decision}")


# ===== Tổng kết =====
print("\n===== TỔNG KẾT =====")
print("Số lần AC HIGH  :", count_high)
print("Số lần AC MEDIUM:", count_medium)
print("Số lần AC OFF   :", count_off)