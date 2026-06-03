# student_name.strip() không làm thay đổi trực tiếp student_name vì chuỗi trong Python là bất biến, phương thức này trả về một chuỗi mới
# student_name.title() không tạo ra kết quả "Nguyen Van A" vì kết quả sau khi xử lý không được gán lại cho biến
# student_code.upper() không làm mã học viên chuyển thành chữ hoa vì chỉ gọi phương thức mà không lưu kết quả trả về
# email.lower() không làm email chuyển thành chữ thường vì chuỗi mới được tạo ra nhưng không được gán lại cho biến email

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)