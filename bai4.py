branch_count = int(input('Nhập số chi nhánh: '))

for branch in range(1, branch_count + 1):
    print(f'Chi nhánh {branch}')
    for classroom in range(1, 3):
        while True:
            student = int(input('Nhập số học viên đi học: '))

            if student < 0:
                print('Số học viên không hợp lệ. Mời nhập lại')
            else:
                break
            
        if student == 0:
            print('Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái')
            continue
            
        if student >= 20:
            print(f'Chi nhánh {branch} - lớp {classroom}: Lớp học ổn định')
        else:
            print(f'Chi nhánh {branch} - lớp {classroom}: Lớp cần được nhắc nhở và theo dõi')