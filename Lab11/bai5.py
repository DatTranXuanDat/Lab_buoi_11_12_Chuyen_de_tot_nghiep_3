import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- 1. ĐỌC DỮ LIỆU ---
current_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(current_dir, "data.csv")

try:
    df = pd.read_csv(path)

    # --- 2. VẼ SCATTER PLOT VỚI MÀU SẮC THEO NHÓM ---
    # Tạo khung hình duy nhất
    plt.figure(figsize=(10, 6))

    # Dùng seaborn để vẽ: 
    # hue="Category" giúp tự động chia màu theo loại sản phẩm
    # palette="viridis" là bộ màu trông rất chuyên nghiệp
    sns.scatterplot(data=df, x="Price", y="Revenue", hue="Category", 
                    s=100, palette="viridis", edgecolor="black", alpha=0.8)

    # --- 3. TRÌNH BÀY BIỂU ĐỒ ---
    plt.title("MỐI QUAN HỆ GIỮA GIÁ BÁN VÀ DOANH THU (PHÂN LOẠI THEO NHÓM)", fontsize=14)
    plt.xlabel("Giá bán (Price)", fontsize=12)
    plt.ylabel("Doanh thu (Revenue)", fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.5)
    
    # Hiển thị chú thích (Legend)
    plt.legend(title='Danh mục', loc='upper left')

    plt.tight_layout()
    plt.show()


except Exception as e:
    print(f"Đã xảy ra lỗi: {e}")