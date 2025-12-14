# 3D Brain Tumor Segmentation (BraTS 2020)

Dự án sử dụng mạng học sâu **3D U-Net** để tự động phân đoạn khối u não từ hình ảnh cộng hưởng từ (MRI) đa phương thức.

---

## 1. Project Overview (Tổng quan dự án)

Dự án tập trung vào việc hỗ trợ chẩn đoán y khoa bằng cách **tự động khoanh vùng các khu vực khối u não** từ dữ liệu MRI 3D.

### 🎯 Mục tiêu (Goal)

Nhận diện **3 khu vực chính của khối u** theo tiêu chuẩn BraTS:

- **WT (Whole Tumor):** Toàn bộ vùng khối u.
- **TC (Tumor Core):** Lõi của khối u.
- **ET (Enhancing Tumor):** Vùng khối u đang phát triển mạnh (tăng cường tương phản).

### 🧠 Dữ liệu (Dataset)

Sử dụng bộ dữ liệu **BraTS 2020**, bao gồm:

- **4 modality MRI** cho mỗi bệnh nhân:

  - T1
  - T1ce (T1 có tăng cường tương phản)
  - T2
  - FLAIR

- **Ground Truth:** Nhãn vùng u được gán thủ công bởi các chuyên gia chẩn đoán hình ảnh.

### 🛠️ Phương pháp tiếp cận (Methodology)

- **Kiến trúc mô hình:**

  - 3D U-Net với các lớp **3D Convolution**, **Max Pooling** và **Upsampling**.

- **Xử lý dữ liệu:**

  - Đọc dữ liệu NIfTI (`.nii.gz`)
  - Chuẩn hóa cường độ tín hiệu
  - Cắt vùng (cropping) để giảm chi phí tính toán

- **Đánh giá mô hình:**

  - Sử dụng **Dice Similarity Coefficient (DSC)** làm:

    - _Loss function_
    - _Metric_ đánh giá độ chính xác phân đoạn

---

## Kiến trúc mô hình (U-Net Architecture)

![Figure 1. U-Net Architecture](docs/unet_architecture.png)

**Hình 1.** Sơ đồ minh họa kiến trúc **U-Net** với cơ chế _encoder–decoder_ và các **skip connections** (copy & crop) giúp bảo toàn thông tin không gian. Ở nhánh encoder sử dụng các khối **Conv 3×3 + ReLU** và **Max Pooling 2×2** để trích xuất đặc trưng đa tỉ lệ; nhánh decoder dùng **Up-Conv 2×2** kết hợp nối kênh từ encoder để tái tạo bản đồ phân đoạn. Lớp **Conv 1×1** ở cuối ánh xạ sang không gian nhãn.

---

## Kết quả huấn luyện (Training Results)

![Figure 2. Training Results](docs/training_results.png)

**Hình 2.** Các đường cong huấn luyện và kiểm định của mô hình, bao gồm:

- **Accuracy** (Train / Validation)
- **Dice Loss**
- **Dice Coefficient**
- **Mean IoU**

**Nhận xét:** Mô hình hội tụ ổn định sau các epoch huấn luyện. Khoảng cách giữa tập huấn luyện và tập validation nhỏ, cho thấy khả năng tổng quát hóa tốt và không có dấu hiệu overfitting rõ rệt.

---

## 2. Cài đặt thư viện (Requirements)

### 🔧 Yêu cầu môi trường

- **Python:** 3.9
  (Đảm bảo tương thích tốt với **TensorFlow 2.15** và **NumPy 1.23.5**)

### 📦 Cài đặt thư viện

Chạy lệnh sau để cài đặt toàn bộ thư viện cần thiết:

```bash
pip install -r requirements.txt
```

---

## 3. Tải dữ liệu (Data Setup)

Dự án sử dụng **script Python** để tự động tải và cấu hình dữ liệu BraTS 2020.

### ⚠️ Yêu cầu

- Có file **`kaggle.json`** (Kaggle API Key)
- Đặt tại thư mục người dùng:

```text
C:\Users\<User>\.kaggle\kaggle.json
```

### ▶️ Cách chạy

Tại thư mục gốc của dự án, chạy:

```bash
python setup_data.py
```

> Script sẽ tự động tải và sắp xếp dữ liệu vào thư mục `input/`.

---

## 4. Chạy chương trình (Run Code)

### 📓 Mở Jupyter Notebook

```bash
jupyter notebook
```

### 📂 Mở notebook chính

Truy cập thư mục `src/` và mở file:

```text
3d-mri-brain-tumor-segmentation-u-net.ipynb
```

### ▶️ Thực thi

- Nhấn **Run All** để bắt đầu huấn luyện và đánh giá mô hình.

---

## 5. Ghi chú

- Thời gian huấn luyện phụ thuộc vào cấu hình phần cứng (GPU được khuyến nghị).
- Có thể điều chỉnh kích thước input, batch size và số epoch trong notebook để tối ưu hiệu năng.

---

📌 _Dự án phục vụ mục đích học tập và nghiên cứu, không thay thế chẩn đoán y khoa chuyên nghiệp._
