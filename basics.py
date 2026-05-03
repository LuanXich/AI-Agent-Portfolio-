# Danh sách invoice mẫu
invoices = [
    {"so_tien": 5000000, "ngay": "2026-04-01", "ncc": "Công ty A"},
    {"so_tien": 3000000, "ngay": "2026-04-05", "ncc": "Công ty B"},
    {"so_tien": 7000000, "ngay": "2026-04-10", "ncc": "Công ty C"}
]
invoices = [
    {"so_tien": 15000000, "ngay": "2026-04-01", "ncc": "Công ty A"},
    {"so_tien": 13000000, "ngay": "2026-04-05", "ncc": "Công ty B"},
    {"so_tien": 17000000, "ngay": "2026-04-10", "ncc": "Công ty C"}
]
invoices = [
    {"so_tien": 25000000, "ngay": "2026-04-01", "ncc": "Công ty A"},
    {"so_tien": 23000000, "ngay": "2026-04-05", "ncc": "Công ty B"},
    {"so_tien": 37000000, "ngay": "2026-04-10", "ncc": "Công ty C"}
]
# Function tính tổng tiền
def tinh_tong_tien(danh_sach):
    tong = 0
    for inv in danh_sach:
        tong += inv["so_tien"]
    return tong

# Function tìm invoice lớn nhất
def invoice_lon_nhat(danh_sach):
    max_inv = max(danh_sach, key=lambda x: x["so_tien"])
    return max_inv

# Function đếm số invoice (bài tập)
def dem_so_invoice(danh_sach):
    return len(danh_sach)

print("Danh sách invoice:", invoices)
print("Tổng tiền tất cả:", tinh_tong_tien(invoices))
print("Invoice lớn nhất:", invoice_lon_nhat(invoices))
print("Số lượng invoice:", dem_so_invoice(invoices))