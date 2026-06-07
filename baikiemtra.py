import json
import os
import csv

danh_sach_sv = []


def tinh_diem_tb(diem_toan, diem_ly, diem_hoa):
    return round((diem_toan + diem_ly + diem_hoa) / 3, 2)


def xep_loai(diem_tb):
   
    if diem_tb < 5.0:
        return "Yếu"
    elif diem_tb < 7.0:
            return "Trung Bình"
    elif diem_tb < 8.0:
        return "Khá"
    else:
        return "Giỏi"


def id_ton_tai(ma_sv):
    for sv in danh_sach_sv:
        if sv["id"] == ma_sv:
            return True
    return False


def tim_sinh_vien(ma_sv=None, ten=None):
    ket_qua = []
    for sv in danh_sach_sv:
        if ma_sv and sv["id"].lower() == ma_sv.lower():
            ket_qua.append(sv)
        elif ten and ten.lower() in sv["ten"].lower():
            ket_qua.append(sv)
    return ket_qua


def nhap_diem(nhan_vien, ten_mon):
    while True:
        try:
            diem = float(input(f"  Nhập điểm {ten_mon}: "))
            if 0 <= diem <= 10:
                return diem
            else:
                print(" Điểm phải trong khoảng 0 - 10. Vui lòng nhập lại.")
        except ValueError:
            print(" Vui lòng nhập số hợp lệ.")


def in_bang_sinh_vien(ds):
    if not ds:
        print("\n Danh sách trống.")
        return

    print("\n" + "=" * 75)
    print(f"  {'STT':<5} {'Mã SV':<10} {'Họ và Tên':<20} {'Toán':>6} {'Lý':>6} {'Hóa':>6} {'TB':>7} {'Xếp Loại':<12}")
    print("-" * 75)
    for i, sv in enumerate(ds, 1):
        print(
            f"  {i:<5} {sv['id']:<10} {sv['ten']:<20} "
            f"{sv['diem_toan']:>6.1f} {sv['diem_ly']:>6.1f} {sv['diem_hoa']:>6.1f} "
            f"{sv['diem_tb']:>7.2f} {sv['xep_loai']:<12}"
        )
    print("=" * 75)
    print(f"  Tổng số sinh viên: {len(ds)}")


def hien_thi_danh_sach():
    global danh_sach_sv

    if os.path.exists("data.json"):
        try:
            with open("data.json", "r", encoding="utf-8") as f:
                danh_sach_sv = json.load(f)
            print(" Đã nạp dữ liệu từ data.json")
        except Exception as e:
            print(f" Lỗi khi đọc data.json: {e}")
    elif os.path.exists("data.csv"):
        try:
            danh_sach_sv = []
            with open("data.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    sv = {
                        "id": row["id"],
                        "ten": row["ten"],
                        "diem_toan": float(row["diem_toan"]),
                        "diem_ly": float(row["diem_ly"]),
                        "diem_hoa": float(row["diem_hoa"]),
                    }
                    sv["diem_tb"] = tinh_diem_tb(sv["diem_toan"], sv["diem_ly"], sv["diem_hoa"])
                    sv["xep_loai"] = xep_loai(sv["diem_tb"])
                    danh_sach_sv.append(sv)
            print("  ✅ Đã nạp dữ liệu từ data.csv")
        except Exception as e:
            print(f" Lỗi khi đọc data.csv: {e}")
    else:
        print(" Không tìm thấy file data.csv hoặc data.json. Bắt đầu với danh sách trống.")

    in_bang_sinh_vien(danh_sach_sv)


def them_moi_sinh_vien():
    print("\n  --- THÊM MỚI SINH VIÊN ---")

    while True:
        ma_sv = input("  Nhập Mã SV: ").strip()
        if not ma_sv:
            print(" Mã SV không được để trống.")
        elif id_ton_tai(ma_sv):
            print(f" Mã SV '{ma_sv}' đã tồn tại. Vui lòng nhập mã khác.")
        else:
            break

    while True:
        ten = input("  Nhập Họ và Tên: ").strip()
        if ten:
            break
        print("  ❌ Tên không được để trống.")

    diem_toan = nhap_diem(ma_sv, "Toán")
    diem_ly   = nhap_diem(ma_sv, "Lý")
    diem_hoa  = nhap_diem(ma_sv, "Hóa")

    dt = tinh_diem_tb(diem_toan, diem_ly, diem_hoa)
    xl = xep_loai(dt)

    sv = {
        "id": ma_sv,
        "ten": ten,
        "diem_toan": diem_toan,
        "diem_ly": diem_ly,
        "diem_hoa": diem_hoa,
        "diem_tb": dt,
        "xep_loai": xl,
    }
    danh_sach_sv.append(sv)
    print(f"\n  ✅ Đã thêm sinh viên '{ten}' | Điểm TB: {dt} | Xếp loại: {xl}")


def cap_nhat_sinh_vien():
    print("\n  --- CẬP NHẬT SINH VIÊN ---")
    ma_sv = input("  Nhập Mã SV cần cập nhật: ").strip()

    for sv in danh_sach_sv:
        if sv["id"] == ma_sv:
            print(f"  Tìm thấy: {sv['ten']} | Toán: {sv['diem_toan']} | Lý: {sv['diem_ly']} | Hóa: {sv['diem_hoa']}")
            print("  Nhập điểm mới (nhấn Enter để giữ nguyên):")

            def nhap_diem_moi(ten_mon, hien_tai):
                val = input(f"  Điểm {ten_mon} [{hien_tai}]: ").strip()
                if val == "":
                    return hien_tai
                try:
                    d = float(val)
                    if 0 <= d <= 10:
                        return d
                    else:
                        print("  ⚠️  Điểm không hợp lệ, giữ nguyên.")
                        return hien_tai
                except ValueError:
                    print("  ⚠️  Nhập không hợp lệ, giữ nguyên.")
                    return hien_tai

            sv["diem_toan"] = nhap_diem_moi("Toán", sv["diem_toan"])
            sv["diem_ly"]   = nhap_diem_moi("Lý",   sv["diem_ly"])
            sv["diem_hoa"]  = nhap_diem_moi("Hóa",  sv["diem_hoa"])

            sv["diem_tb"]  = tinh_diem_tb(sv["diem_toan"], sv["diem_ly"], sv["diem_hoa"])
            sv["xep_loai"] = xep_loai(sv["diem_tb"])
            print(f"  ✅ Đã cập nhật | Điểm TB mới: {sv['diem_tb']} | Xếp loại: {sv['xep_loai']}")
            return

    print(f"  ❌ Không tìm thấy sinh viên có Mã SV '{ma_sv}'.")


def xoa_sinh_vien():
    print("\n  --- XOÁ SINH VIÊN ---")
    ma_sv = input("  Nhập Mã SV cần xoá: ").strip()

    for i, sv in enumerate(danh_sach_sv):
        if sv["id"] == ma_sv:
            xac_nhan = input(f"  Bạn có chắc muốn xoá '{sv['ten']}' (Mã: {ma_sv})? [y/n]: ").strip().lower()
            if xac_nhan == "y":
                danh_sach_sv.pop(i)
                print(f" Đã xoá sinh viên '{sv['ten']}' khỏi danh sách.")
            else:
                print(" Hủy thao tác xoá.")
            return

    print(f" Không tìm thấy sinh viên có Mã SV '{ma_sv}'.")


def tim_kiem_sinh_vien():
    print("\n  --- TÌM KIẾM SINH VIÊN ---")
    tu_khoa = input("  Nhập Tên hoặc Mã SV cần tìm: ").strip()
    if not tu_khoa:
        print("  ❌ Từ khóa tìm kiếm không được để trống.")
        return

    ket_qua = tim_sinh_vien(ma_sv=tu_khoa, ten=tu_khoa)
    seen = set()
    unique = []
    for sv in ket_qua:
        if sv["id"] not in seen:
            seen.add(sv["id"])
            unique.append(sv)

    if unique:
        print(f" Tìm thấy {len(unique)} sinh viên:")
        in_bang_sinh_vien(unique)
    else:
        print(f" Không tìm thấy sinh viên phù hợp với '{tu_khoa}'.")


def sap_xep_danh_sach():
    print("\n  --- SẮP XẾP DANH SÁCH ---")
    print("  1. Sắp xếp theo Điểm TB giảm dần")
    print("  2. Sắp xếp theo Tên tăng dần (A → Z)")
    chon = input("  Chọn tiêu chí (1/2): ").strip()

    match chon:
        case "1":
            danh_sach_sv.sort(key=lambda sv: sv["diem_tb"], reverse=True)
            print("  ✅ Đã sắp xếp theo Điểm TB giảm dần.")
        case "2":
            danh_sach_sv.sort(key=lambda sv: sv["ten"])
            print("  ✅ Đã sắp xếp theo Tên tăng dần (A → Z).")
        case _:
            print("  ❌ Lựa chọn không hợp lệ.")
            return

    in_bang_sinh_vien(danh_sach_sv)


def thong_ke_diem_tb():
    print("\n  --- THỐNG KÊ ĐIỂM TB ---")
    if not danh_sach_sv:
        print("  Danh sách trống.")
        return

    dem = {"Giỏi": 0, "Khá": 0, "Trung Bình": 0, "Yếu": 0}
    for sv in danh_sach_sv:
        if sv["xep_loai"] in dem:
            dem[sv["xep_loai"]] += 1

    tong = len(danh_sach_sv)
    print("\n  " + "=" * 35)
    print(f"  {'Xếp Loại':<15} {'Số SV':>6} {'Tỉ lệ':>8}")
    print("  " + "-" * 35)
    for loai in ["Giỏi", "Khá", "Trung Bình", "Yếu"]:
        so = dem[loai]
        ti_le = (so / tong * 100) if tong > 0 else 0
        print(f"  {loai:<15} {so:>6}   {ti_le:>6.1f}%")
    print("  " + "=" * 35)
    print(f"  {'Tổng cộng':<15} {tong:>6}")


def liet_ke_cao_thap():
    print("\n  --- SINH VIÊN ĐIỂM TB CAO NHẤT / THẤP NHẤT ---")
    if not danh_sach_sv:
        print(" Danh sách trống.")
        return

    diem_cao  = max(sv["diem_tb"] for sv in danh_sach_sv)
    diem_thap = min(sv["diem_tb"] for sv in danh_sach_sv)

    sv_cao  = [sv for sv in danh_sach_sv if sv["diem_tb"] == diem_cao]
    sv_thap = [sv for sv in danh_sach_sv if sv["diem_tb"] == diem_thap]

    print(f"\n Điểm TB cao nhất: {diem_cao}")
    in_bang_sinh_vien(sv_cao)

    print(f"\n Điểm TB thấp nhất: {diem_thap}")
    in_bang_sinh_vien(sv_thap)


def phan_loai_hoc_luc():
    print("\n  --- PHÂN LOẠI HỌC LỰC ---")
    if not danh_sach_sv:
        print(" Danh sách trống.")
        return

    nhom = {"Giỏi": [], "Khá": [], "Trung Bình": [], "Yếu": []}
    for sv in danh_sach_sv:
        nhom[sv["xep_loai"]].append(sv)

    print("\n  Quy tắc phân loại:")
    print("< 5.0       : Yếu")
    print("5.0 - 7.0) : Trung Bình")
    print("[7.0 - 8.0) : Khá")
    print("[8.0 - 10]  : Giỏi")

    for loai in ["Giỏi", "Khá", "Trung Bình", "Yếu"]:
        ds = nhom[loai]
        print(f"\n {loai.upper()} ({len(ds)} sinh viên):")
        if ds:
            in_bang_sinh_vien(ds)
        else:
            print("    (Không có sinh viên)")


def hien_thi_menu():
    print("\n" + "=" * 50)
    print("       QUẢN LÝ DANH SÁCH SINH VIÊN")
    print("=" * 50)
    print("  1.  Hiển thị danh sách sinh viên       ")
    print("  2.  Thêm mới sinh viên                 ")
    print("  3.  Cập nhật thông tin sinh viên       ")
    print("  4.  Xoá sinh viên                      ")
    print("  5.  Tìm kiếm sinh viên                 ")
    print("  6.  Sắp xếp danh sách sinh viên        ")
    print("  7.  Thống kê điểm TB                   ")
    print("  8.  Liệt kê SV có điểm TB cao/thấp nhất")
    print("  9.  Phân loại học lực sinh viên        ")
    print("  10. Thoát                              ")
    print("=" * 50)


def main():
    print("\n  Chào mừng đến với Chương Trình Quản Lý Sinh Viên!")

    while True:
        hien_thi_menu()
        lua_chon = input("Chọn chức năng (1-10): ").strip()

        match lua_chon:
            case "1":
                hien_thi_danh_sach()
            case "2":
                them_moi_sinh_vien()
            case "3":
                cap_nhat_sinh_vien()
            case "4":
                xoa_sinh_vien()
            case "5":
                tim_kiem_sinh_vien()
            case "6":
                sap_xep_danh_sach()
            case "7":
                thong_ke_diem_tb()
            case "8":
                liet_ke_cao_thap()
            case "9":
                phan_loai_hoc_luc()
            case "10":
                print("\n Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!\n")
                break
            case _:
                print(" Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 10.")

        input("\n  Nhấn Enter để tiếp tục...")


if __name__ == "__main__":
    main()