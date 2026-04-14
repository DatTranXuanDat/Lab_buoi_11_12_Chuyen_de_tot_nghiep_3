import pandas as pd
import os
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# 1. TỰ ĐỘNG LẤY ĐƯỜNG DẪN THƯ MỤC CHỨA FILE CODE HIỆN TẠI
current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "time_series_data.csv")

# 2. KIỂM TRA FILE
if os.path.exists(file_path):
    # Đọc dữ liệu
    df = pd.read_csv(file_path)
    
    # Chuẩn hóa (Bài 1)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").set_index("Date")

    # Tạo đặc trưng (Bài 3)
    df["Lag_1"] = df["Value"].shift(1)
    df["MA_3"] = df["Value"].rolling(window=3).mean()
    df["MA_7"] = df["Value"].rolling(window=7).mean()

    # --- THỰC HIỆN BÀI 4 ---
    
    # Bước quan trọng nhất: Xóa các dòng có giá trị rỗng (NaN)
    data = df.dropna()

    # Kiểm tra xem còn đủ dữ liệu để chạy không
    if len(data) > 1:
        # Tách X (đặc trưng) và y (mục tiêu)
        X = data[["Lag_1", "MA_3", "MA_7"]]
        y = data["Value"]

        # Chia dữ liệu: 80% Train, 20% Test theo thứ tự thời gian
        split_index = int(len(data) * 0.8)
        if split_index == 0: split_index = 1 # Đảm bảo có ít nhất 1 dòng để train

        X_train, X_test = X.iloc[:split_index], X.iloc[split_index:]
        y_train, y_test = y.iloc[:split_index], y.iloc[split_index:]

        # Huấn luyện mô hình
        model = LinearRegression()
        model.fit(X_train, y_train)

        # Dự báo
        y_pred = model.predict(X_test)

        # Tính toán MSE
        mse = mean_squared_error(y_test, y_pred)

        print("--- KẾT QUẢ DỰ BÁO ---")
        print(f"MSE: {mse:.4f}")
        
        # In bảng so sánh
        result = pd.DataFrame({"Thực tế": y_test, "Dự báo": y_pred})
        print("\nSo sánh giá trị:")
        print(result)
    else:
        print("Lỗi: Dữ liệu sau khi xóa NaN quá ít (không đủ để train mô hình).")
        print("Gợi ý: Bạn cần file CSV có nhiều hơn 7 dòng dữ liệu.")
else:
    print(f"Lỗi: Không tìm thấy file tại: {file_path}")
    print("Vui lòng copy file 'time_series_data.csv' vào đúng thư mục:")
    print(f"--> {current_dir}")