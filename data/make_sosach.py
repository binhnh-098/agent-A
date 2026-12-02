import openpyxl
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
wb.remove(wb.active)

HEADER_FONT = Font(name="Arial", bold=True, color="FFFFFF")
HEADER_FILL = PatternFill("solid", fgColor="4472C4")
BODY_FONT = Font(name="Arial")
EXAMPLE_FONT = Font(name="Arial", italic=True, color="7F7F7F")

sheets = {
    "KhachHang": ["Ma KH", "Ten", "Dien thoai", "Zalo", "Facebook", "Dia chi",
                  "Loai (le/dai ly/nha thau/doanh nghiep)", "Nguon (FB/Zalo/gioi thieu/goi dien)",
                  "Trang thai (moi/dang tu van/da bao gia/da mua/cham soc lai)",
                  "Ngay lien he gan nhat", "Ghi chu"],
    "SanPham": ["Ma SP", "Ten", "Nhom", "Thong so", "Don vi", "Gia von", "Gia ban le",
                "Gia dai ly", "Bao hanh (thang)", "Ton toi thieu"],
    "NhapXuat": ["Ngay", "Loai (nhap/xuat/tra hang/dieu chinh)", "Ma SP", "So luong",
                 "Don gia", "Ma don/phieu", "Nha cung cap hoac khach", "Nguoi thuc hien", "Ghi chu"],
    "TonKho": ["Ma SP", "Ten", "Ton dau ky", "Tong nhap", "Tong xuat", "Ton cuoi",
               "Ton toi thieu", "Canh bao"],
    "DonHang": ["Ma don", "Ngay", "Ma KH", "San pham / hang muc thi cong", "So luong",
                "Thanh tien", "Chiet khau", "Phai thu", "Da thu", "Con no",
                "Trang thai (bao gia/da chot/dang thi cong/da giao/hoan tat/huy)",
                "Han giao", "Nguoi phu trach"],
    "ThuChi": ["Ngay", "Loai (thu/chi)", "Hang muc", "So tien", "Hinh thuc (tien mat/chuyen khoan)",
               "Ma don lien quan", "Doi tuong", "Ghi chu"],
    "CongNo": ["Doi tuong", "Loai (phai thu/phai tra)", "Ma don", "So tien", "Han thanh toan",
               "Da thanh toan", "Con lai", "So ngay qua han"],
    "BaoHanh": ["Ma don", "Ma KH", "San pham", "Ngay lap dat", "Het han bao hanh",
                "Lan sua chua", "Ghi chu"],
    "NoiDung": ["Ngay dang", "Kenh (fanpage/nhom/Zalo/TikTok)", "Chu de", "Noi dung tom tat",
                "Link", "Luot tuong tac", "Tin nhan phat sinh", "Don phat sinh"],
}

examples = {
    "KhachHang": ["KH001", "Nguyen Van A", "0901234567", "0901234567", "fb.com/nguyenvana",
                  "12 Tran Phu, Hue", "le", "FB", "da mua", "2026-11-20", "Khach quen, mua den LED trang tri"],
    "SanPham": ["SP001", "Man hinh LED P2.5 trong nha", "man hinh LED trong nha",
                "P2.5, 2000 nit, module 320x160mm", "m2", 4500000, 6500000, 5800000, 24, 10],
    "NhapXuat": ["2026-11-01", "nhap", "SP001", 20, 4500000, "PN001", "Cong ty XYZ", "Binh", ""],
    "TonKho": ["SP001", "Man hinh LED P2.5 trong nha", 0,
               "=SUMIFS(NhapXuat!D:D,NhapXuat!C:C,A2,NhapXuat!B:B,\"nhap\")",
               "=SUMIFS(NhapXuat!D:D,NhapXuat!C:C,A2,NhapXuat!B:B,\"xuat\")",
               "=C2+D2-E2", 10, "=IF(F2<G2,\"Can nhap them\",\"\")"],
    "DonHang": ["DH001", "2026-11-25", "KH001", "Man hinh LED P2.5 trong nha 4m2", 4,
                "=E2*'SanPham'!G2", 0, "=F2-G2", 10000000, "=H2-I2", "da chot", "2026-12-05", "Binh"],
    "ThuChi": ["2026-11-25", "thu", "ban hang", 10000000, "chuyen khoan", "DH001", "KH001", ""],
    "CongNo": ["KH001", "phai thu", "DH001", 15000000, "2026-12-05", 10000000, "=D2-F2",
               "=IF(TODAY()>E2,TODAY()-E2,0)"],
    "BaoHanh": ["DH001", "KH001", "Man hinh LED P2.5 trong nha", "2026-12-01", "2028-12-01", 0, ""],
    "NoiDung": ["2026-11-20", "fanpage", "Khuyen mai man hinh LED cuoi nam",
                "Giam 10% cho don tren 20m2", "fb.com/post123", 150, 3, 1],
}

for name, headers in sheets.items():
    ws = wb.create_sheet(name)
    for col, h in enumerate(headers, start=1):
        c = ws.cell(row=1, column=col, value=h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
    ex = examples[name]
    for col, v in enumerate(ex, start=1):
        c = ws.cell(row=2, column=col, value=v)
        c.font = EXAMPLE_FONT
    for col in range(1, len(headers) + 1):
        ws.column_dimensions[get_column_letter(col)].width = 20
    ws.freeze_panes = "A2"

ws = wb.create_sheet("HuongDan", 0)
ws["A1"] = "So sach mau - doanh nghiep den LED / man hinh LED"
ws["A1"].font = Font(name="Arial", bold=True, size=14)
ws["A3"] = "Moi trang tinh la 1 bang du lieu. Dong 2 (chu nghieng, mau xam) la VI DU minh hoa dinh dang - xoa dong nay va nhap du lieu that cua ban tu dong 2."
ws["A3"].font = BODY_FONT
ws["A5"] = "TonKho va mot so cot trong DonHang/CongNo dung cong thuc (SUMIFS, phep tru) de tu dong tinh toan khi ban nhap NhapXuat / ThuChi."
ws["A5"].font = BODY_FONT
ws.column_dimensions["A"].width = 100
ws["A3"].alignment = openpyxl.styles.Alignment(wrap_text=True)
ws["A5"].alignment = openpyxl.styles.Alignment(wrap_text=True)

wb.save("data/so-sach-mau.xlsx")
print("saved")
