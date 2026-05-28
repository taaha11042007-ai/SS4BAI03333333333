print("===== HỆ THỐNG TÌM HÓA ĐƠN MAX / MIN =====")

total_bill = int(input("Nhập số lượng hóa đơn trong ca: "))

max_bill = 0
min_bill = 0

for i in range(1, total_bill + 1):

    bill = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if i == 1:
        max_bill = bill
        min_bill = bill

    if bill > max_bill:
        max_bill = bill

    if bill < min_bill:
        min_bill = bill

print("\n===== KẾT QUẢ =====")
print("Hóa đơn lớn nhất là:", max_bill)
print("Hóa đơn nhỏ nhất là:", min_bill)