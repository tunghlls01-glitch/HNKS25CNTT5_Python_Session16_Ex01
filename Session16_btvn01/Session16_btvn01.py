"""
- raw_diagnosis.strip() và raw_diagnosis.title() trong hàm không hề làm thay đổi giá trị của biến raw_diagnosis. Vì string là bất biến nên khi thay đổi nó tạo ra kết quả mới chứ không cập nhật cũ nên ta phải gán nó 1 biến mới.
- sửa: raw_diagnosis = raw_diagnosis.strip().title()
- extend() của List khi tham số truyền vào là một chuỗi văn bản (String) nó hoạt động như duyệt qua string và append vô mảng từng phần tử duyệt dẫn đến in  'v', 'i', 'E', 'm'  rời rạc
- ta cần thay thế extend() bằng phương thức append()
"""
# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Cố gắng chuẩn hóa tên bệnh
    raw_diagnosis = raw_diagnosis.strip().title()
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(raw_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)