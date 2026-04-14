import pandas as pd
import matplotlib.pyplot as plt
import os

# --- BƯỚC 1: ĐỌC VÀ CHUẨN BỊ DỮ LIỆU (Giống Bài 1) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "time_series_data.csv")

if os.path.exists(file_path):
    df = pd.read_csv(file_path)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")
    df = df.set_index("Date")
    
    # --- BƯỚC 2: THỰC HIỆN BÀI 2 ---
    
    # Tổng hợp theo tháng (Sử dụng "ME" cho các bản Pandas mới hoặc "M" cho bản cũ)
    try:
        monthly_data = df["Value"].resample("ME").sum()
    except ValueError:
        monthly_data = df["Value"].resample("M").sum()

    print("--- Dữ liệu tổng hợp theo tháng ---")
    print(monthly_data)

    # Vẽ biểu đồ
    plt.figure(figsize=(10, 5))
    monthly_data.plot(kind='line', marker='o', color='red', linestyle='--')
    
    plt.title("Tong hop gia tri theo thang")
    plt.xlabel("Thang")
    plt.ylabel("Gia tri")
    plt.grid(True)
    plt.show()

    # Nhận xét nhanh
    print("\n--- Nhận xét ---")
    print(f"Tháng cao nhất: {monthly_data.idxmax().strftime('%Y-%m')}")
    print(f"Tháng thấp nhất: {monthly_data.idxmin().strftime('%Y-%m')}")

else:
    print("Không tìm thấy file CSV. Hãy chạy file tạo dữ liệu trước!")