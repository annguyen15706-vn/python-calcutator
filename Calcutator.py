def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Không thể chia cho 0"
    return a / b

def power(a, b):
    return a ** b

print("=== MÁY TÍNH PYTHON ===")

a = float(input("Nhập số thứ nhất: "))
b = float(input("Nhập số thứ hai: "))

print("Tổng:", add(a, b))
print("Hiệu:", subtract(a, b))
print("Tích:", multiply(a, b))
print("Thương:", divide(a, b))
print("Lũy thừa:", power(a, b))