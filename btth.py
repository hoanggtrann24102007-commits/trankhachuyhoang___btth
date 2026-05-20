while True:
    
    n = int(input("Nhập số lượng nhân viên: "))

    for i in range(n):

        print("\nNhân viên thứ", i + 1)

        ten = input("Nhập tên nhân viên: ")
        ngay = int(input("Nhập số ngày đi làm: "))

        print("Tên nhân viên:", ten)
        print("Số ngày đi làm:", ngay)

        if ngay < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")

    chon = input("\nTiếp tục chương trình? (y/n): ")

    if chon == "n":
        print("Kết thúc chương trình")
        break