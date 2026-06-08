# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    new_prescription = old_prescription[:]
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    new_prescription[0] = "Paracetamol"
    # Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)

# dòng lệnh new_prescription.append("Oresol") 
# lại làm thay đổi cả biến yesterday_prescription nằm tít ở ngoài hàm vì
# Trong Python, khi bạn gán một list cho một biến mới bằng dấu bằng (list_b = list_a), 
# Python không tạo ra một danh sách mới. Nó chỉ tạo ra một cái "nhãn" mới trỏ về cùng một vùng nhớ. 
# Để thực sự tạo ra một "bản sao" (copy) độc lập của List mà không ảnh hưởng đến List gốc, 
# ta có thể dùng những cách [:], .copy()
# new_prescription[0].replace("Panadol", "Paracetamol") vì chỉ được áp dụng với string
