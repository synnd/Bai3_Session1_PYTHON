# Phân tích
# Input : kiểu dữ liệu
# Họ và tên bệnh nhân :  str
# Mã bệnh án : str 
# Khoa/Phòng khám chỉ định : str
# output 
# Phiếu khám bệnh điện tử
# Thông tin bệnh nhân đã nhập
# Thông báo xác nhận tiếp nhận thành công

# Đề xuất giải pháp
# Sử dụng hàm input() để nhập dữ liệu.
# Lưu dữ liệu vào các biến.
# Dùng print() để hiển thị phiếu khám bệnh theo định dạng đẹp và rõ ràng.
# Các hàm sử dụng
# input() : nhập dữ liệu
# print() : xuất dữ liệu ra màn hình


# Thiết kế thuật toán mã giả (Pseudocode)
# Bắt đầu chương trình

# Hiển thị tiêu đề hệ thống

# Nhập họ tên bệnh nhân
# Nhập mã bệnh án
# Nhập khoa/phòng khám

# Hiển thị phiếu khám bệnh điện tử
# Hiển thị họ tên bệnh nhân
# Hiển thị mã bệnh án
# Hiển thị khoa/phòng khám
# Hiển thị thông báo xác nhận

# Kết thúc chương trình


print("----HỆ THỐNG TIẾP NHẬN BỆNH NHÂN----")

# Nhập thông tin 
patient_name = input("Nhập họ và tên bệnh nhân: ")
medical_id = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám: ")

# Hiển thị phiếu khám
print("\n---- PHIẾU KHÁM BỆNH ĐIỆN TỬ ----")
print(
    f'Bệnh nhân : {patient_name}- Mã BA {medical_id} - Phòng khám {department} '   
)

print("-----------------------------------")
print("Tiếp nhận bệnh nhân thành công!")

