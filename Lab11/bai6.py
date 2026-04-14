import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# --- 1. ĐỌC DỮ LIỆU ---
current_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(current_dir, "data.csv")

try:
    df = pd.read_csv(path)

    # --- 2. CHUẨN BỊ BIẾN X VÀ Y ---
    # Ta chọn X (biến độc lập) là 'Price' và Y (biến phụ thuộc) là 'Revenue'
    # Lưu ý: X phải là một DataFrame (2 chiều) nên cần dùng [[ ]]
    X = df[["Price"]] 
    y = df["Revenue"]

    # --- 3. CHIA DỮ LIỆU TRAIN/TEST ---
    # test_size=0.2 tức là 20% dữ liệu dùng để kiểm tra, 80% để học
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # --- 4. HUẤN LUYỆN MÔ HÌNH ---
    model = LinearRegression()
    model.fit(X_train, y_train)

    # --- 5. DỰ ĐOÁN VÀ TÍNH SAI SỐ ---
    y_pred = model.predict(X_test)

    # Tính toán các chỉ số quan trọng
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print("--- KẾT QUẢ MÔ HÌNH HỒI QUY TUYẾN TÍNH ---")
    print(f"Sai số bình phương trung bình (MSE): {mse:.2f}")
    print(f"Hệ số xác định (R-squared): {r2:.2f}")
    print(f"Hệ số hồi quy (Slope/Coefficient): {model.coef_[0]:.2f}")
    print(f"Hệ số chặn (Intercept): {model.intercept_:.2f}")

    # Công thức toán học của mô hình bạn vừa luyện:
    print(f"\n=> Phương trình dự báo: Revenue = {model.coef_[0]:.2f} * Price + {model.intercept_:.2f}")

except Exception as e:
    print(f"Đã xảy ra lỗi: {e}")