import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder

# --- 1. ĐỌC DỮ LIỆU ---
current_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(current_dir, "data.csv")

try:
    df = pd.read_csv(path)

    # --- 2. TIỀN XỬ LÝ ---
    # Chuyển đổi nhãn chữ sang số
    le = LabelEncoder()
    df['Category_Label'] = le.fit_transform(df['Category'])
    
    # Chọn biến Price và Quantity để dự đoán Category
    X = df[["Price", "Quantity"]]
    y = df["Category_Label"]

    # --- 3. CHIA TRAIN/TEST ---
    # stratify=y giúp đảm bảo tập test có đủ các nhóm sản phẩm
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    # --- 4. HUẤN LUYỆN MÔ HÌNH ---
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    # --- 5. DỰ ĐOÁN VÀ HIỂN THỊ KẾT QUẢ ---
    y_pred = model.predict(X_test)
    
    print("--- KẾT QUẢ PHÂN LOẠI (BÀI 7) ---")
    print(f"Độ chính xác (Accuracy): {accuracy_score(y_test, y_pred) * 100:.2f}%")
    
    print("\nBáo cáo chi tiết (Classification Report):")
    # zero_division=0 giúp ẩn các cảnh báo khi dữ liệu quá ít
    report = classification_report(
        y_test, 
        y_pred, 
        target_names=le.classes_, 
        zero_division=0
    )
    print(report)

except Exception as e:
    print(f"Lỗi: {e}")