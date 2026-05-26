# Yêu cầu Input/Output:
# Input: Nhập tuổi(int), huyết áp (int) và đường huyết (int) của bệnh nhân.
# Output: In ra ĐỦ ĐIỀU KIỆN PHẨU THUẬT hoặc TỪ CHỐI PHẪU THUẬT:
# Giải pháp 1: Gộp điều kiện vào một biểu thức duy nhất sử dụng toán tử logic 'and':
# Giải pháp 2: Sử dụng cấu trúc if-elif-else để kiểm tra từng điều kiện riêng biệt và in ra thông báo cụ thể cho từng trường hợp:
# So sánh hai giải pháp:
# Giải pháp 1: Đơn giản, ngắn gọn, nhưng không cung cấp thông tin chi tiết về lý do từ chối phẫu thuật.
# Giải pháp 2: Cung cấp thông tin chi tiết về lý do từ chối phẫu thuật, nhưng dài dòng hơn và phức tạp hơn.

# Triển khai
print("--- HỆ THỐNG ĐÁNH GIÁ ĐIỀU KIỆN PHẪU THUẬT ---")
age = int(input("Nhập tuổi bệnh nhân (năm): "))
blood_pressure = int(input("Nhập huyết áp bệnh nhân (mmHg): "))
blood_sugar = int(input("Nhập đường huyết bệnh nhân (mg/dL): "))
# Kiểm tra tính hợp lệ của input dữ liệu không được nhập số âm
if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Lỗi: Tuổi, huyết áp và đường huyết phải là số dương.")   
else:
# Đánh giá điều kiện phẫu thuật
    if age >= 18 and age <= 75 and blood_pressure >= 90 and blood_pressure <= 140 and blood_sugar <= 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT.")
    else:
        print("TỪ CHỐI PHẪU THUẬT. Vui lòng kiểm tra lại các chỉ số sức khỏe.")