employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)

#dictionary employee gồm những key ở 6 dòng đầu
# vì nó truy cập dữ liệu bằng key, ko truy cập như list
# không có truy cập phần từ bằng index
#muốn lấy mã nhân viên cần viết là employee["employee_id"]
#vì dictionary ko có key name
#key dúng để họ lấy tên nhân viên là "full_name"
#vì key là "status" và nên tạo key mới
#cập nhật trạng thái nhân viên là employee["status"] = "official"
#vì ko có phương thức append()
#không có phương thức append()
#vì ko có ket "team"
#xóa thông tin phòng ban là del employee["department"]