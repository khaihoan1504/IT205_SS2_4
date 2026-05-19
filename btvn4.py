'''
1. Phân tích Input/Output
Input: 3 số nguyên age (tuổi), sys_bp (huyết áp), sugar (đường huyết). 
Điều kiện hợp lệ: Tất cả phải > 0.
Output: Thông báo "ĐỦ ĐIỀU KIỆN", "TỪ CHỐI" (kèm lý do) hoặc "Dữ liệu 
không hợp lệ".
2. Hai giải pháp đề xuất
Giải pháp 1: Gộp điều kiện Sử dụng một câu lệnh if kiểm tra 
tất cả bằng toán tử and.Độ ngắn gọn: Cực ngắn.
Độ phức tạp: Thấp, không 
thụt lề nhiều.
Trải nghiệm: Kém, chỉ báo "Từ chối" chung chung, không rõ lý do y khoa.
Giải pháp 2: Kiểm tra từng bước: Kiểm tra tính hợp lệ
của dữ liệu trước, sau đó kiểm tra từng chỉ số y khoa.
Độ ngắn gọn: Dài hơn.
Độ phức tạp: Dễ đọc hơn vì tách biệt các điều kiện.
Trải nghiệm: Tốt nhất, báo lỗi chi tiết từng chỉ số.
3. Chốt lựa chọn
Em chọn Giải pháp 2.
Lý do: Trong y tế, thông tin chi tiết là "sống còn". Việc báo chính xác
bệnh nhân không đạt ở chỉ số nào giúp điều dưỡng xử lý ngay lập tức thay 
vì phải đoán mò.
Trade-off: Chấp nhận code dài hơn một chút để đổi lấy sự minh bạch và 
an toàn tuyệt đối cho bệnh nhân.
'''

age = int(input('Nhập tuổi: '))
sys_bp = int(input('Nhập huyết áp: '))
sugar = int(input('Nhập đường huyết'))

if (age < 0 or age > 150) or sys_bp < 0 or sugar < 0:
    print('Dữ liệu nhập vào không hợp lệ')
else:
    if age < 75 and (90 < sys_bp and sys_bp < 140) and sugar < 150:
        print('Đủ điều kiện phẫu thuật')
    else: 
        print('Từ chối phẫu thuật')