import pandas as pd
import matplotlib.pyplot as plt
import os

# --- 1. ĐỌC DỮ LIỆU ---
current_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(current_dir, "data.csv")

try:
    df = pd.read_csv(path)

    # --- 2. VẼ BOXPLOT ---
    plt.figure(figsize=(8, 6))
    
    # Vẽ boxplot cho cột 'Price' hoặc 'Revenue'
    # patch_artist=True giúp tô màu cho hộp
    df.boxplot(column="Price", patch_artist=True, 
               boxprops=dict(facecolor="lightblue", color="blue"),
               flierprops=dict(marker='o', markerfacecolor='red', markersize=8))

    # --- 3. TRÌNH BÀY BIỂU ĐỒ ---
    plt.title("BOXPLOT PHÁT HIỆN NGOẠI LỆ (OUTLIERS)", fontsize=14)
    plt.ylabel("Giá trị (USD)", fontsize=12)

    plt.show()

    # --- 4. KIỂM TRA BẰNG SỐ LIỆU ---
    Q1 = df["Price"].quantile(0.25)
    Q3 = df["Price"].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[(df["Price"] < lower_bound) | (df["Price"] > upper_bound)]
    print(f"Ngưỡng trên (Upper Bound): {upper_bound}")
    print(f"Các điểm ngoại lệ tìm thấy:\n{outliers if not outliers.empty else 'Không có ngoại lệ'}")

except FileNotFoundError:
    print("Lỗi: Không tìm thấy file data.csv!")