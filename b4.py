""" 
Bắt đầu chương trình

Nhập tên sinh viên
Nhập mã sinh viên
Nhập email

Chuẩn hóa tên:
    Xóa khoảng trắng đầu/cuối
    Viết hoa chữ cái đầu

Chuẩn hóa mã sinh viên:
    Xóa khoảng trắng đầu/cuối
    Chuyển thành chữ in hoa

Chuẩn hóa email:
    Xóa khoảng trắng đầu/cuối
    Chuyển thành chữ thường

Hiển thị tên
Hiển thị mã sinh viên
Hiển thị email

Kết thúc chương trình
 """
number_of_forms = int(input("Nhập số lượng phiếu đăng ký: "))
if number_of_forms <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:

    for i in range(number_of_forms):

        print(f"\n--- Phiếu đăng ký {i + 1} ---")

        raw_data = input("Nhập thông tin đăng ký: ")

        parts = raw_data.split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirmation_code = (
            student_code
            + "_"
            + course_name.upper().replace(" ", "-")
        )

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_code}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirmation_code}")