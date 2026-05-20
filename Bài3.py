invoice_count = int(input("Nhập số lượng hóa đơn trong ca: "))
first_invoice = int(input("Nhập giá trị hóa đơn thứ 1: "))

max_invoice = first_invoice
min_invoice = first_invoice

for i in range(2, invoice_count + 1):
    invoice_value = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    # hóa đơn lớn nhất
    if invoice_value > max_invoice:
        max_invoice = invoice_value

    # hóa đơn nhỏ nhất
    if invoice_value < min_invoice:
        min_invoice = invoice_value

# In kết quả
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print("Hóa đơn có giá trị cao nhất:", max_invoice, "VND")
print("Hóa đơn có giá trị thấp nhất:", min_invoice, "VND")