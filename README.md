# Image Filtering for Noise Removal and Enhancement
# Lọc nhiễu và tăng cường ảnh

## Project Description / Mô tả dự án

This project implements traditional image filtering techniques for noise removal and enhancement using OpenCV and NumPy. The script demonstrates and compares four different filtering methods:

Dự án này triển khai các kỹ thuật lọc ảnh truyền thống để loại bỏ nhiễu và tăng cường ảnh sử dụng OpenCV và NumPy. Script minh họa và so sánh bốn phương pháp lọc khác nhau:

1. **Mean Filter (3x3)** / Bộ lọc trung bình (3x3)
2. **Gaussian Filter (σ=1)** / Bộ lọc Gaussian (σ=1)
3. **Median Filter (3x3)** / Bộ lọc trung vị (3x3)
4. **Laplacian Sharpening** / Làm sắc nét Laplacian

## Requirements / Yêu cầu

- Python 3.9+
- OpenCV (>=4.5)
- NumPy
- Matplotlib

## Installation / Cài đặt

```bash
pip install opencv-python numpy matplotlib
```

## Usage / Cách sử dụng

```bash
python image_filtering.py
```

## Output / Đầu ra

The script will:
- Load or download a sample image (Lena)
- Add Gaussian noise to the image
- Apply all four filtering methods
- Calculate PSNR for each method
- Save all results to the `results/` directory
- Generate a comparison plot
- Create a Markdown report with analysis

Script sẽ:
- Tải hoặc tải xuống ảnh mẫu (Lena)
- Thêm nhiễu Gaussian vào ảnh
- Áp dụng tất cả bốn phương pháp lọc
- Tính PSNR cho mỗi phương pháp
- Lưu tất cả kết quả vào thư mục `results/`
- Tạo biểu đồ so sánh
- Tạo báo cáo Markdown với phân tích

## Results Directory Structure / Cấu trúc thư mục kết quả

```
results/
├── original.png                          # Original image / Ảnh gốc
├── noisy.png                             # Noisy image / Ảnh có nhiễu
├── filtered_mean_3x3.png                 # Mean filter result / Kết quả bộ lọc trung bình
├── filtered_gaussian_sigma1.png         # Gaussian filter result / Kết quả bộ lọc Gaussian
├── filtered_median_3x3.png              # Median filter result / Kết quả bộ lọc trung vị
├── filtered_laplacian_sharpening.png    # Laplacian sharpening result / Kết quả làm sắc nét Laplacian
├── filtering_comparison.png              # Side-by-side comparison / So sánh cạnh nhau
└── comparison_results.md                # Detailed analysis report / Báo cáo phân tích chi tiết
```

## Methodology / Phương pháp

### 1. Mean Filter / Bộ lọc trung bình
- Simple averaging filter using a 3x3 kernel
- Bộ lọc trung bình đơn giản sử dụng kernel 3x3
- Effective for uniform noise reduction
- Hiệu quả cho việc giảm nhiễu đồng đều

### 2. Gaussian Filter / Bộ lọc Gaussian
- Smooth noise reduction with edge preservation
- Giảm nhiễu mịn với bảo tồn cạnh
- Standard deviation σ = 1.0
- Độ lệch chuẩn σ = 1.0

### 3. Median Filter / Bộ lọc trung vị
- Non-linear filter excellent for salt-and-pepper noise
- Bộ lọc phi tuyến xuất sắc cho nhiễu muối tiêu
- Preserves edges while removing outliers
- Bảo tồn cạnh trong khi loại bỏ ngoại lai

### 4. Laplacian Sharpening / Làm sắc nét Laplacian
- Edge enhancement technique
- Kỹ thuật tăng cường cạnh
- Amplifies high-frequency components
- Khuếch đại các thành phần tần số cao

## Evaluation Metric / Metric đánh giá

**PSNR (Peak Signal-to-Noise Ratio)** is used to quantitatively compare the filtered images with the original image. Higher PSNR values indicate better image quality.

**PSNR (Tỷ số tín hiệu-nhiễu đỉnh)** được sử dụng để so sánh định lượng các ảnh đã lọc với ảnh gốc. Giá trị PSNR cao hơn cho thấy chất lượng ảnh tốt hơn.

## Notes / Lưu ý

- This project uses only traditional computer vision techniques (no deep learning)
- Dự án này chỉ sử dụng các kỹ thuật computer vision truyền thống (không dùng deep learning)
- All code includes bilingual comments (Vietnamese and English)
- Tất cả code bao gồm comment song ngữ (Tiếng Việt và Tiếng Anh)

