# branch_count = int( input("Nhập sô lượng chi nhánh: "))
# month_count = 3

# for month in range(1, month_count + 1):
#     for branch in range(1, branch_count + 1):
#         revenue = int(
#             input(f"Nhập doanh thu Chi nhánh {branch}, thang {month}: ")
#         )
# for month in range(1, month_count + 1):
#     for branch in range(1, branch_count + 1):
#         print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đồng")

# ltvien đang đặt vòng lặp duyệt tháng ở phía ngoài và vòng lặp duyệt chi nhánh ở phía trong
# do đó hệ thống sẽ cố định t1 roi chạy qua lần lượt chi nhánh 1,2,3

# xác định ctruc vòng lặp theo nghiệp vụ
    # vòng lặp ngoài phải duyệt theo chi nhánh 
    # Vòng lặp trong phải duyệt theo tháng

# Sửa lỗi
branch_count = int( input("Nhập sô lượng chi nhánh: "))
month_count = 3
for branch in range (1,branch_count +1):
    print(f"\n Nhập dữ liệu cho chi nhánh {branch}")
    for month in range (1, month_count + 1):
        revenue = int (
            input(f"Nhập doanh thu chi nhánh: {branch}, tháng {month}: ")

        )
        print(f"=> Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")