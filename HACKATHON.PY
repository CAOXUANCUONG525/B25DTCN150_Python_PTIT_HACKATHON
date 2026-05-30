import json
import os

FILE_NAME = "data.json"

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        students = json.load(file)
else:
    students = [
        {
            "ma_sv": "SV001",
            "ten": "Nguyen Van A",
            "toan": 8.5,
            "ly": 7.0,
            "hoa": 9.0,
            "diem_tb": 8.17,
            "xep_loai": "Giỏi"
        },
        {
            "ma_sv": "SV002",
            "ten": "Tran Thi B",
            "toan": 6.5,
            "ly": 7.5,
            "hoa": 8.0,
            "diem_tb": 7.33,
            "xep_loai": "Khá"
        },
        {
            "ma_sv": "SV003",
            "ten": "Le Van C",
            "toan": 5.0,
            "ly": 5.5,
            "hoa": 6.0,
            "diem_tb": 5.5,
            "xep_loai": "Trung Bình"
        },
        {
            "ma_sv": "SV004",
            "ten": "Pham Thi D",
            "toan": 3.5,
            "ly": 4.0,
            "hoa": 4.5,
            "diem_tb": 4.0,
            "xep_loai": "Yếu"
        }
    ]

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


def save_data():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


while True:

    print("\n===== QUẢN LÝ SINH VIÊN =====")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách")
    print("7. Thống kê điểm TB")
    print("8. Sinh viên điểm cao nhất/thấp nhất")
    print("9. Phân loại học lực")
    print("10. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":

            if len(students) == 0:
                print("Danh sách trống!")

            else:
                print("-" * 90)
                print(
                    f"{'Mã SV':<10}"
                    f"{'Tên':<25}"
                    f"{'Toán':<10}"
                    f"{'Lý':<10}"
                    f"{'Hóa':<10}"
                    f"{'TB':<10}"
                    f"{'Xếp loại'}"
                )
                print("-" * 90)

                for sv in students:
                    print(
                        f"{sv['ma_sv']:<10}"
                        f"{sv['ten']:<25}"
                        f"{sv['toan']:<10}"
                        f"{sv['ly']:<10}"
                        f"{sv['hoa']:<10}"
                        f"{sv['diem_tb']:<10}"
                        f"{sv['xep_loai']}"
                    )

        case "2":

            ma_sv = input("Nhập mã sinh viên: ")

            ton_tai = False

            for sv in students:
                if sv["ma_sv"] == ma_sv:
                    ton_tai = True

            if ton_tai:
                print("Mã sinh viên đã tồn tại!")

            else:

                ten = input("Nhập tên sinh viên: ")

                try:
                    toan = float(input("Điểm Toán: "))
                    ly = float(input("Điểm Lý: "))
                    hoa = float(input("Điểm Hóa: "))

                    if (
                        toan < 0 or toan > 10
                        or ly < 0 or ly > 10
                        or hoa < 0 or hoa > 10
                    ):
                        print("Điểm phải từ 0 đến 10!")
                        continue

                    diem_tb = round((toan + ly + hoa) / 3, 2)

                    if diem_tb < 5:
                        xep_loai = "Yếu"
                    elif diem_tb < 7:
                        xep_loai = "Trung Bình"
                    elif diem_tb < 8:
                        xep_loai = "Khá"
                    else:
                        xep_loai = "Giỏi"

                    students.append({
                        "ma_sv": ma_sv,
                        "ten": ten,
                        "toan": toan,
                        "ly": ly,
                        "hoa": hoa,
                        "diem_tb": diem_tb,
                        "xep_loai": xep_loai
                    })

                    save_data()
                    print("Thêm sinh viên thành công!")

                except:
                    print("Dữ liệu không hợp lệ!")

        case "3":

            ma_sv = input("Nhập mã sinh viên cần cập nhật: ")

            found = False

            for sv in students:

                if sv["ma_sv"] == ma_sv:

                    found = True

                    sv["toan"] = float(input("Điểm Toán mới: "))
                    sv["ly"] = float(input("Điểm Lý mới: "))
                    sv["hoa"] = float(input("Điểm Hóa mới: "))

                    sv["diem_tb"] = round(
                        (sv["toan"] + sv["ly"] + sv["hoa"]) / 3, 2
                    )

                    if sv["diem_tb"] < 5:
                        sv["xep_loai"] = "Yếu"
                    elif sv["diem_tb"] < 7:
                        sv["xep_loai"] = "Trung Bình"
                    elif sv["diem_tb"] < 8:
                        sv["xep_loai"] = "Khá"
                    else:
                        sv["xep_loai"] = "Giỏi"

                    save_data()

                    print("Cập nhật thành công!")
                    break

            if not found:
                print("Không tìm thấy sinh viên!")

        case "4":

            ma_sv = input("Nhập mã sinh viên cần xóa: ")

            found = False

            for sv in students:

                if sv["ma_sv"] == ma_sv:

                    found = True

                    confirm = input("Bạn có chắc muốn xóa? (y/n): ")

                    if confirm.lower() == "y":
                        students.remove(sv)
                        save_data()
                        print("Đã xóa thành công!")

                    break

            if not found:
                print("Không tìm thấy sinh viên!")

        case "5":

            keyword = input("Nhập tên hoặc mã SV: ").lower()

            found = False

            for sv in students:

                if (
                    keyword in sv["ma_sv"].lower()
                    or keyword in sv["ten"].lower()
                ):
                    print(sv)
                    found = True

            if not found:
                print("Không tìm thấy sinh viên!")

        case "6":

            print("1. Sắp xếp theo điểm TB giảm dần")
            print("2. Sắp xếp theo tên A-Z")

            kieu = input("Chọn: ")

            match kieu:

                case "1":
                    students.sort(
                        key=lambda sv: sv["diem_tb"],
                        reverse=True
                    )

                case "2":
                    students.sort(
                        key=lambda sv: sv["ten"].lower()
                    )

                case _:
                    print("Lựa chọn không hợp lệ!")
                    continue

            save_data()
            print("Sắp xếp thành công!")

        case "7":

            gioi = 0
            kha = 0
            tb = 0
            yeu = 0

            for sv in students:

                match sv["xep_loai"]:

                    case "Giỏi":
                        gioi += 1

                    case "Khá":
                        kha += 1

                    case "Trung Bình":
                        tb += 1

                    case "Yếu":
                        yeu += 1

            print("\n===== THỐNG KÊ =====")
            print("Giỏi:", gioi)
            print("Khá:", kha)
            print("Trung Bình:", tb)
            print("Yếu:", yeu)

        case "8":

            if len(students) == 0:
                print("Danh sách trống!")

            else:

                max_sv = max(
                    students,
                    key=lambda sv: sv["diem_tb"]
                )

                min_sv = min(
                    students,
                    key=lambda sv: sv["diem_tb"]
                )

                print("\nSinh viên điểm cao nhất:")
                print(max_sv)

                print("\nSinh viên điểm thấp nhất:")
                print(min_sv)

        case "9":

            print("\n===== PHÂN LOẠI HỌC LỰC =====")

            for sv in students:
                print(
                    f"{sv['ma_sv']} - "
                    f"{sv['ten']} - "
                    f"{sv['diem_tb']} - "
                    f"{sv['xep_loai']}"
                )

        case "10":

            save_data()
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")