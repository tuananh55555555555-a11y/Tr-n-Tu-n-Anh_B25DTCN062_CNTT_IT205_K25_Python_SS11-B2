#dict employee gồm 4 key: employee_id,full_name,department,status
# dòng đấy gây lỗi vì sai cú pháp read trong dict 
# không, dict truy cập phần tử thông qua tên key
# lấy mã NV001 viết lệnh: employee["employee_id"] 
# dòng mã sai vì sai cú pháp
#để lấy họ tên nhân viên cần viết như cú pháp sau: employee["full_name"]
# vì sai tên key trong dict
# cần cập nhật trạng thái nhân viên cần dùng key status
# gây lỗi vì append không sử dụng trong dict
#không
#employee["base_salary"] = (15000000) để có thể thêm lương cơ bản trong bảng dict
# muốn xóa thông tin phòng ban cần dùng key department

# Thông tin nhan vien ban đau
employee = {
"employee_id": "NV001",
"full_name": "Nguyen Văn An",
"department": "Python Backend",
"status": "probation"
}
# Lay mã nhan viên
employee["employee_id"] 

# Lấy họ tên nhân viên
employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["employee_status"] = "official"

# Thêm lưong cơ bản
employee["base_salary"] = (15000000)

# Xóa phòng ban
del employee["department"]

print("Mã nhan vien:", employee["employee_id"] )
print("Họ tên nhan vien:", employee["full_name"])
print("Thong tin nhan vien sau xử lý:", employee)