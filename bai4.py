num_input = input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip()

if not num_input.isdigit():
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    n = int(num_input)
    if n <= 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
    else:
        for i in range(n):
            print(f"--- Nhập phiếu đăng ký thứ {i + 1} ---")
            raw_ticket = input(
                "Nhập chuỗi (Họ tên | Tên khóa học | Mã học viên | Email): "
            )

            fields = raw_ticket.split("|")

            count_fields = 0
            for f in fields:
                count_fields += 1

            if count_fields < 4:
                print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
                continue

            name = fields[0].strip().title()
            course = fields[1].strip().title()
            student_id = fields[2].strip().upper()
            email = fields[3].strip().lower()

            count_id_chars = 0
            for char in student_id:
                count_id_chars += 1

            if count_id_chars < 5:
                print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
                continue

            has_at_sign = False
            for char in email:
                if char == "@":
                    has_at_sign = True

            if not has_at_sign:
                print("Email không hợp lệ. Bỏ qua phiếu này")
                continue

            course_code = fields[1].strip().upper().replace(" ", "-")
            confirmation_code = student_id + "_" + course_code

            print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
            print("Học viên:", name)
            print("Khóa học:", course)
            print("Mã học viên:", student_id)
            print("Email:", email)
            print("Mã xác nhận:", confirmation_code)