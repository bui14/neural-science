import kagglehub
import shutil
import os

# 1. Định nghĩa thư mục đích (Đúng theo code train của bạn)
TARGET_FOLDER = "input/brats20-dataset-training-validation"

print("=== BẮT ĐẦU TẢI DỮ LIỆU QUA KAGGLEHUB ===")

# 2. Tải về cache
# (Nó sẽ tự tìm file kaggle.json hoặc bắt bạn đăng nhập 1 lần)
path = kagglehub.dataset_download("awsaf49/brats20-dataset-training-validation")

print(f"[INFO] Dữ liệu đã tải về tại cache: {path}")

# 3. Di chuyển dữ liệu từ cache về thư mục dự án
if not os.path.exists(TARGET_FOLDER):
    print(f"[INFO] Đang copy dữ liệu vào thư mục: {TARGET_FOLDER} ...")
    # Copy toàn bộ cây thư mục
    shutil.copytree(path, TARGET_FOLDER)
    print("[OK] Đã copy xong!")
else:
    print(f"[INFO] Thư mục '{TARGET_FOLDER}' đã tồn tại. Bỏ qua bước copy.")

print("=== HOÀN TẤT! BẠN CÓ THỂ CHẠY FILE TRAIN ĐƯỢC RỒI ===")