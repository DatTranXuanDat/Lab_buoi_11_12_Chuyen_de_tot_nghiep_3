import pandas as pd
import os

# Lấy đường dẫn tuyệt đối đến thư mục chứa file script hiện tại
folder_path = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder_path, "time_series_data.csv")

# Kiểm tra lại một lần nữa
if os.path.exists(file_path):
    # Đọc dữ liệu
    df = pd.read_csv(file_path)
    
    # Chuẩn hóa thời gian (Bắt buộc cho Bài 3)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").set_index("Date")

    # --- THỰC HIỆN BÀI 3 ---
    df["Lag_1"] = df["Value"].shift(1)
    df["MA_3"] = df["Value"].rolling(window=3).mean()
    df["MA_7"] = df["Value"].rolling(window=7).mean()

    print("--- 10 dòng đầu tiên của dữ liệu ---")
    print(df.head(10))
else:
    print(f"Lỗi: Vẫn không tìm thấy file tại: {file_path}")
    print("Mẹo: Hãy đảm bảo file CSV và file .py đang nằm chung trong một thư mục.")