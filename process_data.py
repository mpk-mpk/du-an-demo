"""
BƯỚC 3: XỬ LÝ & PHÂN TÍCH DỮ LIỆU

Mục đích: Biến dữ liệu thô thành features (đặc trưng) mà AI có thể học
"""

import pandas as pd
import numpy as np

# ============================================
# 1. ĐỌC DỮ LIỆU THÔ
# ============================================
print("📖 Đang đọc file login_log.csv...")

# Đọc file CSV với tên cột
df = pd.read_csv("login_log.csv", 
                 names=["timestamp", "ip", "username", "password"])

print(f"✅ Đã đọc {len(df)} dòng dữ liệu")
print("\n🔍 5 dòng đầu tiên:")
print(df.head())

# ============================================
# 2. TẠO CÁC FEATURES (ĐẶC TRƯNG)
# ============================================
print("\n\n🔧 Đang tạo các features...")

# Sắp xếp theo thời gian
df = df.sort_values('timestamp').reset_index(drop=True)

# Feature 1: Khoảng cách thời gian giữa các lần login (giây)
df['time_diff'] = df['timestamp'].diff().fillna(0)

# Feature 2: Đếm số lần thử login trong 1 phút
df['attempts_per_minute'] = df.groupby(
    [df['ip'], (df['timestamp'] // 60)]
)['timestamp'].transform('count')

# Feature 3: Đếm số lần thử login trong 5 phút
df['attempts_per_5min'] = df.groupby(
    [df['ip'], (df['timestamp'] // 300)]
)['timestamp'].transform('count')

# Feature 4: Số lượng username khác nhau từ 1 IP
df['unique_usernames'] = df.groupby('ip')['username'].transform('nunique')

# Feature 5: Độ dài mật khẩu
df['password_length'] = df['password'].str.len()

# ============================================
# 3. GẮN NHÃN (LABELING)
# ============================================
print("\n\n🏷️  Đang gắn nhãn dữ liệu...")

"""
Quy tắc gắn nhãn:
- ATTACK (1): Nếu có >= 5 lần thử trong 1 phút từ cùng 1 IP
- NORMAL (0): Các trường hợp còn lại
"""
df['label'] = (df['attempts_per_minute'] >= 5).astype(int)

print(f"   📊 Số lượng ATTACK: {df['label'].sum()}")
print(f"   📊 Số lượng NORMAL: {len(df) - df['label'].sum()}")

# ============================================
# 4. CHỌN FEATURES ĐỂ TRAIN AI
# ============================================
print("\n\n✨ Các features sẽ dùng để train AI:")

features = [
    'time_diff',           # Khoảng cách thời gian
    'attempts_per_minute', # Số lần thử/phút
    'attempts_per_5min',   # Số lần thử/5 phút
    'unique_usernames',    # Số username khác nhau
    'password_length'      # Độ dài password
]

for i, feature in enumerate(features, 1):
    print(f"   {i}. {feature}")

# ============================================
# 5. LƯU DỮ LIỆU ĐÃ XỬ LÝ
# ============================================
print("\n\n💾 Đang lưu dữ liệu đã xử lý...")

# Chọn các cột cần thiết
processed_df = df[features + ['label']]

# Lưu thành file mới
processed_df.to_csv("processed_data.csv", index=False)

print(f"✅ Đã lưu vào file: processed_data.csv")
print(f"📏 Kích thước: {len(processed_df)} dòng x {len(processed_df.columns)} cột")

# ============================================
# 6. THỐNG KÊ MÔ TẢ
# ============================================
print("\n\n📊 THỐNG KÊ DỮ LIỆU:")
print("="*50)
print(processed_df.describe())

print("\n\n🎉 HOÀN THÀNH BƯỚC 3!")
print("📁 File 'processed_data.csv' đã sẵn sàng cho BƯỚC 4 (Train AI)")
