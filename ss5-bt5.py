
# HỆ THỐNG QUẢN LÝ THỐNG KÊ HỌC VIÊN THEO CHI NHÁNH

while True:

    # HIỂN THỊ MENU
    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Hiển thị hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    # Nhập lựa chọn menu
    menu_choice = int(input("Nhập lựa chọn của bạn: "))

    # CHỨC NĂNG 1
    if menu_choice == 1:

        branch_count = int(input("Nhập số lượng chi nhánh: "))

        # Lưu chi nhánh có nhiều học viên nhất
        max_students = 0
        max_branch = 0

        # Danh sách lớp dưới 10 học viên
        low_student_classes = []

        # Duyệt từng chi nhánh
        for branch in range(1, branch_count + 1):

            print(f"\n--- Chi nhánh {branch} ---")

            class_count = int(
                input("Nhập số lượng lớp học: ")
            )

            total_students = 0

            # Duyệt từng lớp
            for classroom in range(1, class_count + 1):

                student_count = int(
                    input(
                        f"Nhập số học viên lớp {classroom}: "
                    )
                )

                # ==================================
                # EDGE CASE 1:
                # SỐ HỌC VIÊN ÂM
                # ==================================
                while student_count < 0:
                    print(
                        "Số học viên không hợp lệ. "
                        "Vui lòng nhập lại."
                    )

                    student_count = int(
                        input(
                            f"Nhập lại số học viên lớp "
                            f"{classroom}: "
                        )
                    )

                # Cộng tổng học viên
                total_students += student_count

                # Kiểm tra lớp dưới 10 học viên
                if student_count < 10:
                    low_student_classes.append(
                        f"Chi nhánh {branch} - "
                        f"Lớp {classroom}"
                    )

            # In tổng học viên của chi nhánh
            print(
                f"Tổng số học viên "
                f"chi nhánh {branch}: "
                f"{total_students}"
            )

            # Kiểm tra chi nhánh đông học viên nhất
            if total_students > max_students:
                max_students = total_students
                max_branch = branch


        # IN BÁO CÁO THỐNG KÊ


        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print(
            f"Chi nhánh có nhiều học viên nhất: "
            f"Chi nhánh {max_branch} "
            f"({max_students} học viên)"
        )


        # EDGE CASE 3:
        # KHÔNG CÓ LỚP NÀO DƯỚI 10 HỌC VIÊN

        if len(low_student_classes) == 0:
            print("Không có lớp nào dưới 10 học viên")

        else:
            print("\nDanh sách lớp dưới 10 học viên:")

            for classroom in low_student_classes:
                print(classroom)

    # CHỨC NĂNG 2
    elif menu_choice == 2:

        print("\n===== HƯỚNG DẪN SỬ DỤNG =====")

        print("- Chọn chức năng từ menu.")
        print("- Nhập số lượng chi nhánh.")
        print("- Nhập số lớp học của từng chi nhánh.")
        print("- Nhập số học viên của từng lớp.")
        print("- Hệ thống sẽ tự động thống kê.")

    # CHỨC NĂNG 3
    elif menu_choice == 3:

        print("Thoát chương trình")
        break

    # EDGE CASE 2:
    # MENU KHÔNG HỢP LỆ
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")