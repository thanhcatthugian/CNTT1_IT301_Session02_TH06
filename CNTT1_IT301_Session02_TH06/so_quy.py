"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)]. Sổ xếp theo thời gian.
"""
import sys
import timeit

OPENING = 2000000          # tiền quỹ đầu ca
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]

def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    """Số dư cuối = OPENING + tổng THU - tổng CHI."""
    total_income = 0
    total_outcome = 0
    for i in book:
        if i[1]=="THU":
            total_income+=i[2]
        elif i[1]=="CHI":
            total_outcome+=i[2]
    final_finance = OPENING+total_income-total_outcome
    return final_finance


def running_balances(book):
    """List số dư ngay sau từng giao dịch, theo thứ tự sổ. Phải làm trong một lượt duyệt (O(n)),
    không tính lại từ đầu cho mỗi dòng."""
    balance = OPENING
    result = []
    sorted_list = sorted(book,key=lambda x:x[0],reverse=True)
    for i in sorted_list:
        if i[1]=="THU":
            balance+=i[2]
            result.append(balance)
        elif i[1]=="CHI":
            balance-=i[2]
            result.append(balance)
    return result

def next_code(book):
    """Mã giao dịch tiếp theo: "GD" + số thứ tự (ít nhất 3 chữ số), số thứ tự = số giao dịch hiện có + 1."""
    lastest_code = book[-1][0]
    take_number = lastest_code[2:]
    new_code = "GD"+f"{(int(take_number)+1):03}"
    return new_code

def add_tx(book, kind_text, amount_text):
    """Ghi giao dịch vào cuối sổ, trả về giao dịch mới. Lỗi (sổ giữ nguyên):
    "Loại giao dịch phải là THU hoặc CHI", "Số tiền phải là số nguyên dương",
    "Không đủ tiền trong quỹ: số dư <tiền>" (khi CHI lớn hơn số dư)."""
    current_balance = running_balances(book)[-1]
    if not( kind_text=="THU" or kind_text=="CHI"):
        print("Loại giao dịch phải là THU hoặc CHI")
    elif not(amount_text.isdigit()) or int(amount_text) <= 0:
        print("Số tiền phải là số nguyên dương")
    elif int(amount_text) > current_balance:
        print(f"Không đủ tiền trong quỹ: số dư {current_balance}")
    else:
        new_book = [next_code(book),kind_text,int(amount_text)]
        book.append(new_book)
        return new_book

def totals(book):
    """(tổng THU, tổng CHI, số dư cuối)."""
    total_income = 0
    total_outcome = 0
    for i in book:
        if i[1]=="THU":
            total_income+=i[2]
        elif i[1]=="CHI":
            total_outcome+=i[2]
    final_balance = balance(book)
    return {
        "total_income": total_income,
        "total_outcome": total_outcome,
        "final_balance": final_balance
    }


def top_expenses(book, k):
    """k khoản CHI lớn nhất, lớn trước; bằng nhau giữ thứ tự trong sổ; không làm đổi book."""
    sorted_list = sorted(book,key=lambda x:x[2],reverse=True)
    m_list = []
    for i in sorted_list:
        if i[1]=="CHI":
            m_list.append(i)
    return m_list[:k]


def benchmark(sizes, number=10):
    """Với từng n trong sizes, trên make_big_book(n): đo bằng timeit thời gian một lần balance (ms)
    và lấy sys.getsizeof của list sổ (byte). Trả về list bộ (n, ms, byte)."""
    result = []
    for i in sizes:
        book = make_big_book(i)
        balance(book)
        total_seconds = timeit.timeit(lambda: balance(book), number=number)
        ms = (total_seconds / number) * 1000
        byte_size = sys.getsizeof(book)
        result.append((i, ms, byte_size))
    return result