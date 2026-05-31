product_info = ("SP001", "Áo polo nam", "Size L", 299000)
# SP001 nằm ở vị trí index 0
# Code cũ dùng product_info[1] nên lấy ra áo polo nam nên sai vị trí
product_code = product_info[0]
# Áo polo nam nằm ở vị trí index 1
# Code cũ dùng product_info[2] nên lấy ra size l mneen sai vị trí
product_name = product_info[1]
# Tuple không có phương thức .length Muốn đếm số phần tử phải dùng hàm len
product_length = len(product_info)
# Tuple là kiểu dữ liệu bất biến Không thể sửa trực tiếp bằng toán tử gán
# Vì vậy cần tạo một tuple mới giữ nguyên 3 phần tử đầu và thay giá bán mới
product_info = (product_info[0],product_info[1],product_info[2],279000)
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)