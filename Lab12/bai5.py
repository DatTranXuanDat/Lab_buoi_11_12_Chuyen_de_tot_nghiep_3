import pandas as pd
import os
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# 1. Đường dẫn và đọc file
current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "time_series_data.csv")

if os.path.exists(file_path):
    df = pd.read_csv(file_path)
    
    # Tạo cột Quantity giả lập nếu chưa có
    if "Quantity" not in df.columns:
        import numpy as np
        np.random.seed(42)
        df["Quantity"] = np.random.randint(10, 100, size=len(df))

    # 2. Chuẩn hóa dữ liệu
    X = df[["Value", "Quantity"]]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 3. Chạy KMeans
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df["Cluster"] = kmeans.fit_predict(X_scaled)

    # 4. Vẽ biểu đồ với chú thích đầy đủ
    plt.figure(figsize=(10, 7))
    
    # Màu sắc cho từng cụm
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
    for i in range(3):
        cluster_data = df[df["Cluster"] == i]
        plt.scatter(cluster_data["Value"], cluster_data["Quantity"], 
                    c=colors[i], label=f'Cụm {i}', s=100, alpha=0.7, edgecolors='k')

    # Vẽ và chú thích Tâm cụm (Centroids)
    centroids = scaler.inverse_transform(kmeans.cluster_centers_)
    plt.scatter(centroids[:, 0], centroids[:, 1], 
                c='red', marker='X', s=250, label='Tâm cụm (Centroid)')

    # --- THÊM CHÚ THÍCH (ANNOTATION) CHO TỪNG TÂM CỤM ---
    for i, point in enumerate(centroids):
        plt.annotate(f"Tâm {i}", (point[0], point[1]), 
                     textcoords="offset points", xytext=(0,10), 
                     ha='center', fontsize=12, fontweight='bold', color='red')

    # Thiết lập tiêu đề và nhãn trục
    plt.title("Phân cụm khách hàng bằng thuật toán K-Means", fontsize=14)
    plt.xlabel("Giá trị giao dịch (Value)", fontsize=12)
    plt.ylabel("Số lượng sản phẩm (Quantity)", fontsize=12)
    
    # Chú thích bảng màu (Legend)
    plt.legend(loc='upper right', shadow=True)
    
    # Thêm lưới để dễ quan sát tọa độ
    plt.grid(True, linestyle='--', alpha=0.5)
    
    plt.show()

else:
    print("Không tìm thấy file CSV!")