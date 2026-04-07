import matplotlib.pyplot as plt

# Dữ liệu từ thực nghiệm (bạn có thể thay số thực tế từ máy bạn vào đây)
algorithms = ['SHA-256', 'Argon2', 'Bcrypt']
times = [0.003, 5.10, 28.02]

# Vẽ biểu đồ
plt.figure(figsize=(10, 6))
bars = plt.barh(algorithms, times, color=['#e74c3c', '#3498db', '#2ecc71'])

# Trang trí biểu đồ
plt.xlabel('Thời gian thực thi (Giây)', fontsize=12)
plt.title('So sánh thời gian băm 100 mật khẩu (Benchmark)', fontsize=14, pad=20)
plt.grid(axis='x', linestyle='--', alpha=0.7)

# Thêm nhãn số liệu vào từng cột
for bar in bars:
    width = bar.get_width()
    plt.text(width + 0.5, bar.get_y() + bar.get_height()/2, 
             f'{width:.3f} s', va='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.show()