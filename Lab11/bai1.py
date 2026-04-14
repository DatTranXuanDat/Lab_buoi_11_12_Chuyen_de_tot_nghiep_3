import pandas as pd
import os

# Tự động lấy thư mục chứa file bai1.py đang chạy
current_dir = os.path.dirname(os.path.abspath(__file__))
# Kết nối với tên file để có đường dẫn hoàn chỉnh
path = os.path.join(current_dir, "data.csv")

try:
    # 1. Đọc dữ liệu
    df = pd.read_csv(path)
    
    # 2. Hiển thị 5 dòng đầu
    print("--- 5 Dòng đầu ---")
    print(df.head())
    
    # 3. Thông tin dữ liệu
    print("\n--- Thông tin ---")
    df.info()
    
    # 4. Thống kê
    print("\n--- Thống kê ---")
    print(df.describe())

except FileNotFoundError:
    print("Vẫn không tìm thấy file! Hãy đảm bảo data.csv nằm cùng thư mục với bai1.py")