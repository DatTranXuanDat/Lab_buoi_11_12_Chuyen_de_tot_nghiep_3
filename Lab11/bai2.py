import pandas as pd
import matplotlib.pyplot as plt
import os

# --- BƯỚC 1: ĐỌC DỮ LIỆU (Bắt buộc phải có để 'df' tồn tại) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(current_dir, "data.csv")

try:
    df = pd.read_csv(path)

    # --- BƯỚC 2: NHÓM DỮ LIỆU ---
    # Nhóm theo 'Category' và tính tổng 'Revenue'
    # Lưu ý: Tên cột phải khớp chính xác với file data.csv của bạn
    group_data = df.groupby("Category")["Revenue"].sum()

    # --- BƯỚC 3: VẼ BIỂU ĐỒ ---
    plt.figure(figsize=(8, 6))
    
    # Vẽ biểu đồ cột từ dữ liệu đã nhóm
    group_data.plot(kind="bar", color=['#3498db', '#e74c3c', '#2ecc71'])

    # Thêm tiêu đề và nhãn
    plt.title("TONG DOANH THU THEO DANH MUC", fontsize=14)
    plt.xlabel("Danh muc sản phẩm", fontsize=12)
    plt.ylabel("Doanh thu (USD)", fontsize=12)
    
    # Xoay nhãn trục X nằm ngang cho đẹp
    plt.xticks(rotation=0)

    # Hiển thị biểu đồ
    plt.tight_layout()
    plt.show()

except FileNotFoundError:
    print("Lỗi: Không tìm thấy file data.csv. Hãy chắc chắn nó nằm cùng thư mục với file code này.")
except KeyError as e:
    print(f"Lỗi: Không tìm thấy cột {e} trong dữ liệu. Hãy kiểm tra lại tên cột trong file CSV.")