import pandas as pd
import os

# 1. Lấy đường dẫn của thư mục chứa file script hiện tại (bai1.py)
current_dir = os.path.dirname(os.path.abspath(__file__))

# 2. Kết hợp với tên file để tạo đường dẫn tuyệt đối
file_path = os.path.join(current_dir, "time_series_data.csv")

# Kiểm tra xem file có tồn tại không trước khi đọc để tránh lỗi
if os.path.exists(file_path):
    # Đọc dữ liệu
    df = pd.read_csv(file_path)

    # Chuyển cột ngày sang kiểu datetime
    df["Date"] = pd.to_datetime(df["Date"])

    # Sắp xếp dữ liệu theo thời gian tăng dần
    df = df.sort_values("Date")

    # Đặt cột ngày làm index
    df = df.set_index("Date")

    # Hiển thị 10 dòng đầu tiên
    print("--- 10 dòng đầu tiên của dữ liệu ---")
    print(df.head(10))

    # Nhận xét dữ liệu
    print("\n--- Nhận xét ---")
    if df.index.is_monotonic_increasing:
        print("Dữ liệu đã được sắp xếp theo thời gian tăng dần.")
    else:
        print("Dữ liệu chưa được sắp xếp tăng dần.")
else:
    print(f"Lỗi: Không tìm thấy file tại đường dẫn: {file_path}")
    print("Vui lòng đảm bảo file CSV nằm cùng thư mục với file Python của bạn.")