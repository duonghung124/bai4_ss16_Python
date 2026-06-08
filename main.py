
patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_index(records, patient_id):
    for i, record in enumerate(records):
        if record.split('-')[0] == patient_id.upper():
            return i
    return -1

def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    print("--- DANH SÁCH BỆNH NHÂN ---")
    for i, r in enumerate(records, 1):
        parts = r.split('-')
        print(f"{i}. [{parts[0]}] {parts[1]:<15} | Năm sinh: {parts[2]} | Chẩn đoán: {parts[3]}")

def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    ma_bn = input("Nhập mã bệnh nhân: ").strip().upper()
    if find_patient_index(records, ma_bn) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    ten = input("Nhập tên bệnh nhân: ").strip().replace('-', ' ').title()
    nam_sinh = input("Nhập năm sinh: ")
    
    current_year = 2026
    if not nam_sinh.isdigit() or not (1900 <= int(nam_sinh) <= current_year):
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return
    
    chan_doan = input("Nhập chẩn đoán: ").strip().replace('-', ' ').capitalize()
    new_record = f"{ma_bn}-{ten}-{nam_sinh}-{chan_doan}"
    records.append(new_record)
    print("Thêm hồ sơ bệnh nhân thành công!")

def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    ma_bn = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    idx = find_patient_index(records, ma_bn)
    
    if idx == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {ma_bn}!")
        return
    
    parts = records[idx].split('-')
    print(f"Tìm thấy bệnh nhân: {parts[1]}\nChẩn đoán hiện tại: {parts[3]}")
    new_diag = input("Nhập chẩn đoán mới: ").strip().replace('-', ' ').capitalize()
    
    parts[3] = new_diag
    records[idx] = "-".join(parts)
    print("Cập nhật chẩn đoán thành công!")

def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    counts = {"tre_em": 0, "truong_thanh": 0, "cao_tuoi": 0}
    current_year = 2026
    
    for r in records:
        age = current_year - int(r.split('-')[2])
        if age < 16: counts["tre_em"] += 1
        elif 16 <= age <= 60: counts["truong_thanh"] += 1
        else: counts["cao_tuoi"] += 1
        
    print(f"Trẻ em: {counts['tre_em']} bệnh nhân")
    print(f"Trưởng thành: {counts['truong_thanh']} bệnh nhân")
    print(f"Người cao tuổi: {counts['cao_tuoi']} bệnh nhân")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án\n2. Thêm hồ sơ bệnh nhân mới\n3. Cập nhật chẩn đoán\n4. Báo cáo phân loại tuổi\n5. Thoát")
        choice = input("Chọn chức năng (1-5): ")
        if choice == '1': display_records(patient_records)
        elif choice == '2': add_patient(patient_records)
        elif choice == '3': update_diagnosis(patient_records)
        elif choice == '4': generate_age_report(patient_records)
        elif choice == '5':
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

if __name__ == "__main__":
    main()