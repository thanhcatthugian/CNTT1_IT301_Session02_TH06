"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark,SAMPLE_BOOK

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    """Một dòng giao dịch: "GD001 | THU | 450.000đ"."""
    return f"{tx[0]} | {tx[1]} | {tx[2]:,}đ"


def view_menu(book):
    if len(book)==0:
        raise ValueError("Sổ quỹ trống")
    """Chức năng 1, menu phụ: 1 toàn bộ kèm số dư sau mỗi giao dịch; 2 k giao dịch gần nhất (mới nhất trước)."""
    while True:
            choice = str(input("""1. toàn bộ kèm số dư sau mỗi giao dịch
2. k giao dịch gần nhất
3. Quay lai menu chinh
lua chon cua ban: """)).strip()
            if not (choice.isdigit()):
                print("Can phai chon so nguyen tu 1 den 3")
            decision = int(choice)
            match decision:
                case 1:
                    for i in range(len(book)):
                        print(f"{format_tx(book[i])}"+f" So du: {running_balances(book)[i]:,}đ")
                case 2:
                    k = input("Nhap so k: ").strip()
                    if not(k.isdigit()) or k=="" or int(k)<=0:
                        print("k can la mot so nguyen duong")
                    num = int(k)
                    if num > len(book):
                        print(f"k can nam trong khoang tu 1 den {len(book)}")
                    lst = sorted(book, key = lambda x:x[0],reverse=True)
                    print(lst[:num])
                case 3:
                    print("Dang quay lai menu chinh")
                    break
                case _:
                    print("Can phai chon so nguyen tu 1 den 3")

def add_menu(book):
    """Chức năng 2: hỏi loại và số tiền; in mã mới và số dư hoặc "Lỗi: <thông báo>"."""
    kind = input("Loại THU(CHI): ").strip().upper()
    amount = input("Số tiền: ").strip()
    try:
        print(format_tx(add_tx(book,kind,amount)))
    except ValueError as b:
        print(f"Lỗi: {b}")


def report_menu(book):
    if len(book)==0:
        raise ValueError("Sổ quỹ trống")
    """Chức năng 3, menu phụ: 1 tổng thu, tổng chi, số dư; 2 top 3 khoản chi lớn nhất."""
    while True:
        choice = str(input("""1. Tổng thu
2. Tổng chi
3. Số dư 
4. Top 3 khoản chi lớn nhất
5. Quay lai menu chinh
lua chon cua ban: """)).strip()
        if not (choice.isdigit()):
            print("Can phai chon so nguyen tu 1 den 5")
        decision = int(choice)
        match decision:
            case 1:
                print(f"Tong thu: {totals(book)["total_income"]}")
            case 2:
                print(f"Tong chi: {totals(book)["total_outcome"]}")
            case 3:
                print(f"So du: {totals(book)["final_balance"]}")
            case 4:
                print(f"Top 3 khoan chi lon nhat: {top_expenses(book,3)}")
            case 5:
                print("Dang quay lai menu chinh")
                break
            case _:
                print("Can phai chon so nguyen tu 1 den 5")

def benchmark_menu():
    """Chức năng 4: in bảng thời gian tính số dư và kích thước list sổ với n = 20.000, 40.000, 80.000."""
    rows = benchmark([20000, 40000, 80000])
    print(f"{'n':>10} | {'Thời gian (ms)':>16} | {'Kích thước (byte)':>18}")
    print("-" * 50)
    for n, ms, byte_size in rows:
        n_str = f"{n:,}".replace(",", ".")
        byte_str = f"{byte_size:,}".replace(",", ".")
        print(f"{n_str:>10} | {ms:>16.4f} | {byte_str:>18}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    while True:
        show_menu()
        choice = str(input("Choice: ")).strip()
        if not (choice.isdigit()):
            print("Can phai chon so nguyen tu 1 den 5")
        decision = int(choice)
        match decision:
            case 1:
                view_menu(make_book())
            case 2:
                add_menu(make_book())
            case 3:
                report_menu(make_book())
            case 4:
                benchmark_menu()
            case 5:
                print("Thanks for using")
                break
            case _:
                print("Can phai chon so nguyen tu 1 den 5")



if __name__ == "__main__":
    main()
