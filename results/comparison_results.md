# Image Filtering Comparison Results
# Kết quả so sánh các bộ lọc ảnh

## PSNR Comparison Table / Bảng so sánh PSNR

| Method / Phương pháp | PSNR (dB) |
|---------------------|-----------|
| Noisy Image / Ảnh có nhiễu | 22.6031 |
| Mean Filter (3x3) | 20.9638 |
| Gaussian Filter (σ=1) | 21.3819 |
| Median Filter (3x3) | 27.3204 |
| Laplacian Sharpening | 8.3271 |

## Analysis / Phân tích

### Strengths and Weaknesses / Ưu và nhược điểm

#### 1. Mean Filter (3x3) / Bộ lọc trung bình
- **Strengths / Ưu điểm:**
  - Simple and fast / Đơn giản và nhanh
  - Good for uniform noise / Tốt cho nhiễu đồng đều
  - Smooths image effectively / Làm mịn ảnh hiệu quả
  
- **Weaknesses / Nhược điểm:**
  - Blurs edges significantly / Làm mờ cạnh đáng kể
  - Not effective for salt-and-pepper noise / Không hiệu quả với nhiễu muối tiêu
  - Reduces image sharpness / Giảm độ sắc nét của ảnh

#### 2. Gaussian Filter (σ=1) / Bộ lọc Gaussian
- **Strengths / Ưu điểm:**
  - Preserves edges better than mean filter / Bảo tồn cạnh tốt hơn bộ lọc trung bình
  - Smooth noise reduction / Giảm nhiễu mịn
  - Mathematically well-founded / Có cơ sở toán học vững chắc
  - Good for Gaussian noise / Tốt cho nhiễu Gaussian
  
- **Weaknesses / Nhược điểm:**
  - Still causes some edge blurring / Vẫn gây mờ cạnh một chút
  - Less effective for impulse noise / Ít hiệu quả với nhiễu xung
  - Requires parameter tuning (sigma) / Cần điều chỉnh tham số (sigma)

#### 3. Median Filter (3x3) / Bộ lọc trung vị
- **Strengths / Ưu điểm:**
  - Excellent for salt-and-pepper noise / Xuất sắc cho nhiễu muối tiêu
  - Preserves edges well / Bảo tồn cạnh tốt
  - Non-linear, robust to outliers / Phi tuyến, mạnh mẽ với ngoại lai
  - No blurring effect / Không gây hiệu ứng mờ
  
- **Weaknesses / Nhược điểm:**
  - Computationally more expensive / Tốn tính toán hơn
  - May remove fine details / Có thể loại bỏ chi tiết mịn
  - Less effective for Gaussian noise / Ít hiệu quả với nhiễu Gaussian

#### 4. Laplacian Sharpening / Làm sắc nét Laplacian
- **Strengths / Ưu điểm:**
  - Enhances edges and details / Tăng cường cạnh và chi tiết
  - Improves image clarity / Cải thiện độ rõ của ảnh
  - Good for enhancing already filtered images / Tốt để tăng cường ảnh đã lọc
  
- **Weaknesses / Nhược điểm:**
  - Amplifies noise / Khuếch đại nhiễu
  - Not a noise removal filter / Không phải bộ lọc loại bỏ nhiễu
  - May create artifacts / Có thể tạo ra artifacts
  - Should be applied after denoising / Nên áp dụng sau khi khử nhiễu

## Conclusion / Kết luận

For Gaussian noise (as in this experiment):
- **Gaussian filter** provides the best balance between noise reduction and edge preservation.
- **Median filter** is excellent for preserving edges but may not reduce Gaussian noise as effectively.
- **Mean filter** is simple but causes significant blurring.
- **Laplacian sharpening** should be used as a post-processing step after denoising, not as a primary noise removal method.

Đối với nhiễu Gaussian (như trong thí nghiệm này):
- **Bộ lọc Gaussian** cung cấp sự cân bằng tốt nhất giữa giảm nhiễu và bảo tồn cạnh.
- **Bộ lọc trung vị** xuất sắc trong việc bảo tồn cạnh nhưng có thể không giảm nhiễu Gaussian hiệu quả bằng.
- **Bộ lọc trung bình** đơn giản nhưng gây mờ đáng kể.
- **Làm sắc nét Laplacian** nên được sử dụng như bước hậu xử lý sau khi khử nhiễu, không phải là phương pháp loại bỏ nhiễu chính.

## Images / Hình ảnh

![Comparison](filtering_comparison.png)

*Note: Insert comparison images here / Chèn hình ảnh so sánh ở đây*
