import tkinter as tk
from tkinter import messagebox

danh_sach_o_nhap = []

#PHẦN 1: THUẬT TOÁN KHỬ GAUSS VÀ ĐƯA RA NHỮNG TÍNH CHẤT

def khu_gauss(mt_goc):
    so_hang = len(mt_goc)
    so_cot = len(mt_goc[0])
    sai_so = 1e-9

    mt = []
    for i in range(so_hang):
        hang = []
        for j in range(so_cot):
            hang.append(float(mt_goc[i][j]))
        mt.append(hang)

    hang_hien_tai = 0
    cot_hien_tai = 0
    cot_tru = []
    so_lan_hoan_doi = 0

    while hang_hien_tai < so_hang and cot_hien_tai < so_cot:
        vi_tri_max = hang_hien_tai
        for i in range(hang_hien_tai + 1, so_hang):
            if abs(mt[i][cot_hien_tai]) > abs(mt[vi_tri_max][cot_hien_tai]):
                vi_tri_max = i

        if abs(mt[vi_tri_max][cot_hien_tai]) < sai_so:
            cot_hien_tai += 1
            continue

        cot_tru.append(cot_hien_tai)

        if vi_tri_max != hang_hien_tai:
            mt[hang_hien_tai], mt[vi_tri_max] = mt[vi_tri_max], mt[hang_hien_tai]
            so_lan_hoan_doi += 1

        for i in range(hang_hien_tai + 1, so_hang):
            ti_le = mt[i][cot_hien_tai] / mt[hang_hien_tai][cot_hien_tai]
            for j in range(cot_hien_tai, so_cot):
                mt[i][j] -= ti_le * mt[hang_hien_tai][j]
                if abs(mt[i][j]) < sai_so:
                    mt[i][j] = 0.0

        hang_hien_tai += 1
        cot_hien_tai += 1

    rank = len(cot_tru)

    if so_hang == so_cot:
        dinh_thuc = (-1) ** so_lan_hoan_doi
        for i in range(so_hang):
            dinh_thuc *= mt[i][i]
        if abs(dinh_thuc) < sai_so:
            dinh_thuc = 0.0
    else:
        dinh_thuc = None

    vecto_co_so = []
    for j in cot_tru:
        vecto = []
        for i in range(so_hang):
            vecto.append(mt_goc[i][j])
        vecto_co_so.append(vecto)

    return mt, rank, vecto_co_so, dinh_thuc

# PHẦN 2: CÁC HÀM NỐI GIAO DIỆN VỚI khu_gauss

def tao_luoi_ma_tran():
    for widget in khung_ma_tran.winfo_children():
        widget.destroy()
    danh_sach_o_nhap.clear()

    try:
        so_hang = int(o_hang.get())
        so_cot = int(o_cot.get())
        if so_hang <= 0 or so_cot <= 0 or so_hang > 10 or so_cot > 10:
            messagebox.showwarning("Giới hạn", "Nhập số hàng và cột từ 1 đến 10!")
            return
    except ValueError:
        messagebox.showerror("Lỗi", "Số hàng và số cột phải là số nguyên!")
        return

    if not khung_ma_tran.winfo_ismapped():
        khung_ma_tran.pack(pady=5, before=nut_giai)

    for i in range(so_hang):
        hang_o = []
        for j in range(so_cot):
            o = tk.Entry(khung_ma_tran, width=6, justify="center", font=("Arial", 11))
            o.grid(row=i, column=j, padx=4, pady=4)
            hang_o.append(o)
        danh_sach_o_nhap.append(hang_o)

def phan_tich_ma_tran():
    if not danh_sach_o_nhap:
        messagebox.showwarning("Nhắc nhở", "Hãy tạo ma trận trước!")
        return

    # 1. Gom dữ liệu từ các ô Entry
    mt_goc = []
    try:
        for hang_o in danh_sach_o_nhap:
            hang_so = []
            for o in hang_o:
                hang_so.append(float(o.get()))
            mt_goc.append(hang_so)
    except ValueError:
        messagebox.showerror("Lỗi dữ liệu", "Tất cả phần tử trong ma trận phải là số!")
        return

    # 2. Gọi hàm khu_gauss
    mt_bac_thang, rank, vecto_co_so, dinh_thuc = khu_gauss(mt_goc)
    so_cot = len(mt_goc[0])
    so_chieu_nghiem = so_cot - rank

    # 3. In kết quả lên khung Text
    khung_ket_qua.config(state="normal")
    khung_ket_qua.delete("1.0", tk.END)

    khung_ket_qua.insert(tk.END, "1. MA TRẬN BẬC THANG:\n")
    for hang in mt_bac_thang:
        dong_chu = ""
        for x in hang:
            if abs(x) < 1e-9:
                x = 0.0
            dong_chu += f"{x:8.2f}  "
        khung_ket_qua.insert(tk.END, dong_chu + "\n")

    khung_ket_qua.insert(tk.END, "\n2. HẠNG, ĐỊNH THỨC & SỐ CHIỀU NGHIỆM:\n")
    khung_ket_qua.insert(tk.END, f"   - Hạng của ma trận (Rank): {rank}\n")
    khung_ket_qua.insert(tk.END, f"   - Số chiều không gian nghiệm (Thỏa Mãn AX=0): {so_chieu_nghiem}\n")
    if dinh_thuc is not None:
        trang_thai = "Khả nghịch" if abs(dinh_thuc) >= 1e-9 else "Không khả nghịch"
        khung_ket_qua.insert(tk.END, f"   - Định thức (Det): {dinh_thuc:.2f} ({trang_thai})\n")
    else:
        khung_ket_qua.insert(tk.END, "   - Định thức (Det): Không xác định (chỉ có ở ma trận vuông)\n")

    khung_ket_qua.insert(tk.END, "\n3. CÁC VECTƠ CƠ SỞ CỦA MA TRẬN:\n")
    if not vecto_co_so:
        khung_ket_qua.insert(tk.END, "   Không có (Ma trận không)\n")
    else:
        so_thu_tu = 1
        for vec in vecto_co_so:
            chuoi_vec = ""
            for x in vec:
                if abs(x) < 1e-9:
                    x = 0.0
                if chuoi_vec != "":
                    chuoi_vec += ", "
                chuoi_vec += f"{x:.2f}"
            khung_ket_qua.insert(tk.END, f"   v{so_thu_tu} = ({chuoi_vec})\n")
            so_thu_tu += 1

    khung_ket_qua.config(state="disabled")

# PHẦN 3: THIẾT KẾ GIAO DIỆN VỚI TKINTER

cua_so = tk.Tk()
cua_so.title("Phân tích Ma trận - Khử Gauss")
cua_so.geometry("560x560")

khung_kich_thuoc = tk.Frame(cua_so)
khung_kich_thuoc.pack(pady=10)

tk.Label(khung_kich_thuoc, text="Số hàng:").grid(row=0, column=0, padx=5)
o_hang = tk.Entry(khung_kich_thuoc, width=5, justify="center")
o_hang.grid(row=0, column=1, padx=5)


tk.Label(khung_kich_thuoc, text="Số cột:").grid(row=0, column=2, padx=5)
o_cot = tk.Entry(khung_kich_thuoc, width=5, justify="center")
o_cot.grid(row=0, column=3, padx=5)


tk.Button(khung_kich_thuoc, text="Tạo ma trận", bg="#1976D2", fg="white", command=tao_luoi_ma_tran).grid(row=0, column=4, padx=10)

khung_ma_tran = tk.LabelFrame(cua_so, text="Nhập các phần tử ma trận", padx=10, pady=10)

nut_giai = tk.Button(cua_so, text="Khử Gauss & Phân tích", bg="#2E7D32", fg="white", font=("Arial", 10, "bold"), command=phan_tich_ma_tran)
nut_giai.pack(pady=10)

khung_ket_qua = tk.Text(cua_so, font=("Consolas", 10), state="disabled", bg="#F5F5F5")
khung_ket_qua.pack(fill="both", expand=True, padx=15, pady=(0, 15))

cua_so.mainloop()
