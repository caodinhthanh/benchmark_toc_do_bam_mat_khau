import hashlib
import time
import bcrypt
import sys
from argon2 import PasswordHasher

# Khởi tạo đối tượng Argon2
ph = PasswordHasher()

def read_passwords_from_file(filename, limit=100):
    """Hàm đọc danh sách mật khẩu từ file txt."""
    passwords = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                pwd = line.strip() 
                if pwd:
                    passwords.append(pwd)
                if len(passwords) >= limit:
                    break
        return passwords
    except FileNotFoundError:
        print(f"\n[LỖI] Không tìm thấy file '{filename}'.")
        print("Hãy đảm bảo file txt nằm cùng thư mục với file code này.\n")
        return []

# Hàm tạo giao diện thanh tiến trình (Progress Bar) động
def print_progress_bar(iteration, total, prefix='', length=40):
    percent = ("{0:.1f}").format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    bar = '█' * filled_length + '-' * (length - filled_length)
    # Dùng \r để ghi đè dòng hiện tại, tạo hiệu ứng chuyển động
    sys.stdout.write(f'\r{prefix} |{bar}| {percent}% ({iteration}/{total})')
    sys.stdout.flush()
    if iteration == total:
        print() 


# BƯỚC 1: ĐỌC DỮ LIỆU
password_list = read_passwords_from_file('10k-most-common.txt', limit=100)
total_pwd = len(password_list)

if total_pwd == 0:
    exit()

print(f"\n=== ĐÃ TẢI {total_pwd} MẬT KHẨU. BẮT ĐẦU MÔ PHỎNG TẤN CÔNG ===\n")

# BƯỚC 2: BENCHMARK SHA-256
print("[1] Đang băm bằng SHA-256 (Thuật toán tốc độ cao)...")
start_time = time.time()
for i, pwd in enumerate(password_list):
    salt = b"random_salt" 
    pwd_bytes = pwd.encode('utf-8')
    hashlib.sha256(salt + pwd_bytes).hexdigest()
    # Cập nhật giao diện sau mỗi lần băm
    print_progress_bar(i + 1, total_pwd, prefix='Tiến độ:')
time_sha256 = time.time() - start_time
print(f"-> Hoàn thành SHA-256 trong: {time_sha256:.5f} giây\n")


# BƯỚC 3: BENCHMARK BCRYPT
print("[2] Đang băm bằng Bcrypt (Thuật toán cố tình chạy chậm)...")
start_time = time.time()
for i, pwd in enumerate(password_list):
    pwd_bytes = pwd.encode('utf-8')
    bcrypt.hashpw(pwd_bytes, bcrypt.gensalt())
    print_progress_bar(i + 1, total_pwd, prefix='Tiến độ:')
time_bcrypt = time.time() - start_time
print(f"-> Hoàn thành Bcrypt trong: {time_bcrypt:.5f} giây\n")


# BƯỚC 4: BENCHMARK ARGON2
print("[3] Đang băm bằng Argon2 (Thuật toán yêu cầu RAM khắt khe)...")
start_time = time.time()
for i, pwd in enumerate(password_list):
    ph.hash(pwd) 
    print_progress_bar(i + 1, total_pwd, prefix='Tiến độ:')
time_argon2 = time.time() - start_time
print(f"-> Hoàn thành Argon2 trong: {time_argon2:.5f} giây\n")


# BƯỚC 5: TỔNG KẾT
print("==================================================")
print("     KẾT QUẢ SO SÁNH (Thời gian băm 100 mật khẩu) ")
print("==================================================")
print(f"- Bcrypt chậm hơn SHA-256 khoảng : {time_bcrypt / time_sha256:,.0f} lần")
print(f"- Argon2 chậm hơn SHA-256 khoảng : {time_argon2 / time_sha256:,.0f} lần")
print("==================================================\n")