import pandas as pd
import matplotlib.pyplot as plt
import os

# --- 1. ĐỌC DỮ LIỆU ---
current_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(current_dir, "data.csv")

try:
    df = pd.read_csv(path)

    # --- 2. VẼ HISTOGRAM ---
    plt.figure(figsize=(9, 6))
    
    # Vẽ histogram cho cột 'Price' (Giá bán) hoặc 'Revenue' (Doanh thu)
    # bins=5: Chia dữ liệu thành 5 khoảng (cột)
    df["Price"].plot(kind="hist", bins=5, color='purple', edgecolor='black', alpha=0.7)

    # --- 3. TRÌNH BÀY BIỂU ĐỒ ---
    plt.title("PHÂN PHỐI CỦA GIÁ BÁN (PRICE)", fontsize=14)
    plt.xlabel("Giá sản phẩm (USD)", fontsize=12)
    plt.ylabel("Số lượng sản phẩm (Tần suất)", fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7) # Thêm lưới ngang cho dễ nhìn

    plt.show()

    # --- 4. NHẬN XÉT DỮ LIỆU ---
    # Gợi ý cách xem số liệu để nhận xét:
    print("--- Thống kê nhanh để nhận xét ---")
    print(f"Giá nhỏ nhất: {df['Price'].min()}")
    print(f"Giá lớn nhất: {df['Price'].max()}")
    print(f"Giá trung bình: {df['Price'].mean()}")

except FileNotFoundError:
    print("Lỗi: Không tìm thấy file data.csv!")