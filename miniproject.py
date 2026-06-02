staff_manager = []
while True :
    choice = input("""
                   QUẢN LÝ NHÂN SỰ - STAFF MANAGER
                   1. thêm nhân viên mới
                   2. danh sách nhân viên
                   3. tìm kiếm nhân viên (theo mã)
                   4. xóa nhân viên khỏi hệ thống
                   5. thoát chương trình
                   mời bạn nhập lựa chọn:  """)
    if choice == "5" :
        print("thoát chương trình")
        break
    if choice == "1" :
        employee_id = input("nhập ID: ")
        while True :
            employee_name = input(" nhập tên nhân viên: ")
            if employee_name == "" :
                print("tên nhân viên không được để trống")
                continue 
            else :
                break
        while True :
            salary = float(input(" nhập mức lương: "))
            if salary <= 0 :
                print("mức lương không hợp lệ!")
                continue
            else :
                break
    print(f"thêm nhân viên thành công! ID: {employee_id}")
    
    
    if choice == "2" :
        for  manager in staff_manager :
            if len(manager) == 0 :
                print(" danh sách sản phẩm rỗng")
            else :
                print(f""" ID               | tên nhân viên           | mức lương
                      ----------------------------------------------------------------------
                      {manager[employee_id]}  {manager[employee_name]}  {manager[salary]}
                      
                    """)
                
    if choice == "3" :
        id_search = int(input("nhập ID cần tìm kiếm : ")).strip()
        flag = False 
        for search in staff_manager :
            if id_search == int(search["employee_id"]) :
                flag = True
                print(f"{search["employee_id"]}, {search["employee_name"]}, {search["salary"]}")
                break
        if flag == False :
            print(f"không tìm thấy nhân viên có ID {id_search}")
    if choice == "4" :
        id_search = input("nhập ID cần xóa : ")
        flag = False 
        for index, search in enumerate (staff_manager ):
            
               flag = True
        if flag == False :
            print(f"không tìm thấy nhân viên có ID {id_search}")