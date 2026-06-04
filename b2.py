
# 1. Biến total_points = 100 được khai báo ở ngoài hàm => đây là biến toàn cục (Global).
#
# 2. Trong hàm add_reward_points, khi viết:
#       total_points = total_points + points_earned
#    Python coi total_points bên trong hàm là biến cục bộ (Local) mới,
#    nhưng chưa được gán giá trị ban đầu => gây lỗi:
#    UnboundLocalError: local variable 'total_points' referenced before assignment
#
# 3. Nếu chỉ đọc (print) biến total_points trong hàm thì không lỗi,
#    nhưng khi gán thì Python bắt buộc coi đó là biến local.
#  viết hàm dạng pure function,
#    nhận tổng điểm cũ và điểm mới làm tham số, sau đó return tổng điểm mới.
#    => Không phụ thuộc vào biến toàn cục, rõ ràng và ít lỗi ngầm hơn

# Hàm cộng điểm thưởng (pure function)
def add_reward_points(current_points, points_earned):
    new_total = current_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return new_total   # Trả về tổng điểm mới

# Tổng điểm ban đầu của khách hàng
total_points = 100

# Khách mua hàng được thưởng 50 điểm
total_points = add_reward_points(total_points, 50)

# In ra kết quả cuối cùng
print("Tổng điểm hiện tại của khách hàng:", total_points)
