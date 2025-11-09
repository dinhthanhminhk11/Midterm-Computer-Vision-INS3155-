# Comparative Analysis Report
# Báo cáo phân tích so sánh

## Computer Vision Project - Comparative Analysis
## Dự án Computer Vision - Phân tích so sánh

This document provides a comprehensive comparative analysis of three computer vision tasks:
- **Part A**: Image Filtering (Noise Removal and Enhancement)
- **Part B**: 3D Reconstruction from Stereo Images
- **Part C**: Image Stitching for Panorama Creation

Tài liệu này cung cấp phân tích so sánh toàn diện cho ba nhiệm vụ computer vision:
- **Phần A**: Lọc ảnh (Loại bỏ nhiễu và tăng cường)
- **Phần B**: Tái tạo 3D từ ảnh stereo
- **Phần C**: Ghép ảnh để tạo panorama

---

## Part A: Image Filtering
## Phần A: Lọc ảnh

### Overview / Tổng quan

This section compares four image filtering techniques for noise removal and enhancement:
- Mean Filter (3x3 kernel)
- Gaussian Filter (σ=1)
- Median Filter (3x3 kernel)
- Laplacian Sharpening

Phần này so sánh bốn kỹ thuật lọc ảnh để loại bỏ nhiễu và tăng cường:
- Bộ lọc trung bình (kernel 3x3)
- Bộ lọc Gaussian (σ=1)
- Bộ lọc trung vị (kernel 3x3)
- Làm sắc nét Laplacian

### Quantitative Evaluation / Đánh giá định lượng

#### PSNR Comparison Table / Bảng so sánh PSNR

| Method / Phương pháp | PSNR (dB) | Improvement over Noisy / Cải thiện so với ảnh nhiễu |
|---------------------|-----------|-----------------------------------------------------|
| **Noisy Image** / Ảnh có nhiễu | 20.25 | Baseline / Cơ sở |
| **Mean Filter (3x3)** | 29.64 | +9.39 dB |
| **Gaussian Filter (σ=1)** | 30.97 | +10.72 dB |
| **Median Filter (3x3)** | 27.83 | +7.58 dB |
| **Laplacian Sharpening** | 7.12 | -13.13 dB |

**Key Observations / Quan sát chính:**
- **Gaussian Filter** achieves the highest PSNR (30.97 dB), indicating best noise reduction while preserving image quality
- **Mean Filter** provides good improvement (+9.39 dB) but lower than Gaussian
- **Median Filter** shows moderate improvement (+7.58 dB)
- **Laplacian Sharpening** significantly degrades PSNR (-13.13 dB) as it amplifies noise rather than removing it

**Quan sát chính:**
- **Bộ lọc Gaussian** đạt PSNR cao nhất (30.97 dB), cho thấy giảm nhiễu tốt nhất trong khi bảo tồn chất lượng ảnh
- **Bộ lọc trung bình** cung cấp cải thiện tốt (+9.39 dB) nhưng thấp hơn Gaussian
- **Bộ lọc trung vị** cho thấy cải thiện vừa phải (+7.58 dB)
- **Làm sắc nét Laplacian** làm giảm PSNR đáng kể (-13.13 dB) vì nó khuếch đại nhiễu thay vì loại bỏ

### Comparative Analysis / Phân tích so sánh

#### 1. Mean Filter vs Gaussian Filter

| Aspect / Khía cạnh | Mean Filter | Gaussian Filter |
|-------------------|------------|----------------|
| **PSNR** | 29.64 dB | **30.97 dB** ✓ |
| **Edge Preservation** / Bảo tồn cạnh | Poor / Kém | **Good / Tốt** ✓ |
| **Noise Reduction** / Giảm nhiễu | Good / Tốt | **Excellent / Xuất sắc** ✓ |
| **Computational Speed** / Tốc độ tính toán | **Fast / Nhanh** ✓ | Moderate / Vừa phải |
| **Blurring Effect** / Hiệu ứng mờ | **High / Cao** | Low / Thấp ✓ |
| **Best For** / Tốt nhất cho | Uniform noise / Nhiễu đồng đều | **Gaussian noise / Nhiễu Gaussian** ✓ |

**Strengths / Ưu điểm:**
- **Mean Filter**: Simple implementation, fast computation, effective for uniform noise
- **Gaussian Filter**: Better edge preservation, smoother results, mathematically well-founded

**Weaknesses / Nhược điểm:**
- **Mean Filter**: Significant edge blurring, poor performance in textured regions
- **Gaussian Filter**: Slightly slower, requires parameter tuning (sigma)

#### 2. Median Filter vs Gaussian Filter

| Aspect / Khía cạnh | Median Filter | Gaussian Filter |
|-------------------|--------------|----------------|
| **PSNR** | 27.83 dB | **30.97 dB** ✓ |
| **Salt-Pepper Noise** / Nhiễu muối tiêu | **Excellent / Xuất sắc** ✓ | Moderate / Vừa phải |
| **Gaussian Noise** / Nhiễu Gaussian | Moderate / Vừa phải | **Excellent / Xuất sắc** ✓ |
| **Edge Preservation** / Bảo tồn cạnh | **Good / Tốt** ✓ | Good / Tốt |
| **Computational Cost** / Chi phí tính toán | **Low / Thấp** ✓ | Moderate / Vừa phải |
| **Smoothness** / Độ mịn | Moderate / Vừa phải | **High / Cao** ✓ |

**Strengths / Ưu điểm:**
- **Median Filter**: Excellent for impulse noise (salt-and-pepper), preserves edges well, no blurring
- **Gaussian Filter**: Better for Gaussian noise, smoother results, higher PSNR

**Weaknesses / Nhược điểm:**
- **Median Filter**: Lower PSNR for Gaussian noise, may remove fine details
- **Gaussian Filter**: Less effective for impulse noise

#### 3. Laplacian Sharpening Analysis

| Aspect / Khía cạnh | Laplacian Sharpening |
|-------------------|---------------------|
| **PSNR** | 7.12 dB (worst / tệ nhất) |
| **Purpose** / Mục đích | Edge enhancement / Tăng cường cạnh |
| **Noise Removal** / Loại bỏ nhiễu | **No / Không** - Amplifies noise / Khuếch đại nhiễu |
| **Best Use Case** | Post-processing after denoising / Hậu xử lý sau khử nhiễu |

**Key Insight / Hiểu biết chính:**
Laplacian sharpening should **NOT** be applied directly to noisy images. It is designed for edge enhancement and should be used as a post-processing step after noise removal.

Làm sắc nét Laplacian **KHÔNG NÊN** được áp dụng trực tiếp cho ảnh có nhiễu. Nó được thiết kế để tăng cường cạnh và nên được sử dụng như bước hậu xử lý sau khi loại bỏ nhiễu.

### Qualitative Visual Inspection / Kiểm tra trực quan định tính

#### Visual Quality Assessment / Đánh giá chất lượng trực quan

1. **Noise Reduction / Giảm nhiễu:**
   - ✓ **Gaussian Filter**: Best visual quality, smooth appearance
   - ✓ **Mean Filter**: Good noise reduction but noticeable blurring
   - ✓ **Median Filter**: Good for removing outliers, preserves edges
   - ✗ **Laplacian**: Amplifies noise, creates artifacts

2. **Edge Preservation / Bảo tồn cạnh:**
   - ✓ **Gaussian Filter**: Best balance between smoothing and edge preservation
   - ✓ **Median Filter**: Good edge preservation, no blurring
   - ✗ **Mean Filter**: Significant edge blurring
   - ✓ **Laplacian**: Enhances edges (but amplifies noise)

3. **Overall Quality / Chất lượng tổng thể:**
   - **Best**: Gaussian Filter (σ=1)
   - **Good**: Mean Filter (3x3) for uniform noise
   - **Good**: Median Filter (3x3) for salt-pepper noise
   - **Worst**: Laplacian Sharpening (on noisy images)

### Recommendations / Khuyến nghị

| Scenario / Tình huống | Recommended Method / Phương pháp khuyến nghị |
|----------------------|--------------------------------------------|
| **Gaussian noise** / Nhiễu Gaussian | **Gaussian Filter (σ=1)** |
| **Salt-pepper noise** / Nhiễu muối tiêu | **Median Filter (3x3)** |
| **Uniform noise** / Nhiễu đồng đều | **Mean Filter (3x3)** |
| **Edge enhancement** / Tăng cường cạnh | **Laplacian Sharpening** (after denoising / sau khử nhiễu) |
| **Best overall** / Tốt nhất tổng thể | **Gaussian Filter (σ=1)** |

---

## Part B: 3D Reconstruction from Stereo Images
## Phần B: Tái tạo 3D từ ảnh stereo

### Overview / Tổng quan

This section compares two disparity estimation algorithms for 3D reconstruction:
- **Block Matching (BM)**: Local stereo matching algorithm
- **Semi-Global Block Matching (SGBM)**: Improved version with global optimization

Phần này so sánh hai thuật toán ước tính disparity cho tái tạo 3D:
- **Block Matching (BM)**: Thuật toán stereo matching cục bộ
- **Semi-Global Block Matching (SGBM)**: Phiên bản cải tiến với tối ưu hóa toàn cục

### Quantitative Evaluation / Đánh giá định lượng

#### Disparity Statistics Comparison / So sánh thống kê Disparity

| Metric / Metric | Block Matching (BM) | SGBM |
|----------------|---------------------|------|
| **Mean Disparity** | 606.60 | **30.78** ✓ |
| **Std Disparity** | 130.56 | **14.29** ✓ |
| **Min Disparity** | 9.00 | **0.56** ✓ |
| **Max Disparity** | 1008.00 | **63.00** ✓ |
| **Valid Pixels** | 6,309 | **157,590** ✓ |
| **Coverage (%)** | 2.05% | **51.30%** ✓ |

**Key Observations / Quan sát chính:**
- **SGBM** provides significantly better coverage (51.30% vs 2.05%), indicating more reliable disparity estimation
- **SGBM** shows more consistent disparity values (lower std: 14.29 vs 130.56)
- **SGBM** produces smoother and more accurate disparity maps
- **BM** has very low coverage, suggesting many invalid or unreliable matches

**Quan sát chính:**
- **SGBM** cung cấp độ phủ tốt hơn đáng kể (51.30% vs 2.05%), cho thấy ước tính disparity đáng tin cậy hơn
- **SGBM** cho thấy giá trị disparity nhất quán hơn (std thấp hơn: 14.29 vs 130.56)
- **SGBM** tạo bản đồ disparity mịn và chính xác hơn
- **BM** có độ phủ rất thấp, cho thấy nhiều cặp khớp không hợp lệ hoặc không đáng tin cậy

### Comparative Analysis / Phân tích so sánh

#### Block Matching vs SGBM

| Aspect / Khía cạnh | Block Matching (BM) | SGBM |
|-------------------|-------------------|------|
| **Coverage** / Độ phủ | 2.05% | **51.30%** ✓ |
| **Accuracy** / Độ chính xác | Low / Thấp | **High / Cao** ✓ |
| **Smoothness** / Độ mịn | Poor / Kém | **Excellent / Xuất sắc** ✓ |
| **Computational Speed** / Tốc độ tính toán | **Fast / Nhanh** ✓ | Moderate / Vừa phải |
| **Memory Usage** / Sử dụng bộ nhớ | **Low / Thấp** ✓ | High / Cao |
| **Textureless Regions** / Vùng không có texture | Poor / Kém | **Good / Tốt** ✓ |
| **Occlusion Handling** / Xử lý occlusion | Poor / Kém | **Better / Tốt hơn** ✓ |
| **Sub-pixel Accuracy** / Độ chính xác dưới pixel | No / Không | **Yes / Có** ✓ |
| **Global Consistency** / Tính nhất quán toàn cục | No / Không | **Yes / Có** ✓ |

### Strengths and Weaknesses / Ưu và nhược điểm

#### Block Matching (BM)

**Strengths / Ưu điểm:**
- ✓ **Fast computation**: Simple algorithm, efficient for real-time applications
- ✓ **Low memory usage**: Only requires local window comparisons
- ✓ **Simple implementation**: Straightforward block comparison approach
- ✓ **Good for textured regions**: Works well when there is sufficient texture

**Weaknesses / Nhược điểm:**
- ✗ **Low coverage**: Only 2.05% valid pixels in our test
- ✗ **Sensitive to noise**: Can produce noisy disparity maps
- ✗ **Poor in textureless regions**: Struggles with uniform areas
- ✗ **Discrete disparity values**: Limited to integer pixel shifts
- ✗ **No global consistency**: Each pixel processed independently
- ✗ **Limited occlusion handling**: Poor ability to handle occluded regions

#### Semi-Global Block Matching (SGBM)

**Strengths / Ưu điểm:**
- ✓ **High coverage**: 51.30% valid pixels (25x better than BM)
- ✓ **Better accuracy**: More consistent and reliable disparity estimation
- ✓ **Smoother disparity maps**: Global consistency through path aggregation
- ✓ **Better in textureless regions**: Path-based optimization helps
- ✓ **Sub-pixel accuracy**: Can achieve sub-pixel disparity estimation
- ✓ **Occlusion handling**: Better handling of occluded areas through consistency checks

**Weaknesses / Nhược điểm:**
- ✗ **Slower computation**: Multiple path optimizations increase computation time
- ✗ **Higher memory usage**: Requires storing costs for multiple paths
- ✗ **More parameters to tune**: P1, P2, uniqueness ratio, etc.
- ✗ **Still sensitive to noise**: Can be affected by image noise

### Qualitative Visual Inspection / Kiểm tra trực quan định tính

#### Visual Quality Assessment / Đánh giá chất lượng trực quan

1. **Disparity Map Quality / Chất lượng bản đồ Disparity:**
   - ✓ **SGBM**: Smooth, continuous disparity maps with good coverage
   - ✗ **BM**: Sparse, noisy disparity maps with many holes

2. **3D Point Cloud Quality / Chất lượng đám mây điểm 3D:**
   - ✓ **SGBM**: Dense, accurate point clouds with good surface reconstruction
   - ✗ **BM**: Sparse point clouds with many missing regions

3. **Edge Preservation / Bảo tồn cạnh:**
   - ✓ **SGBM**: Better preserves object boundaries
   - ✗ **BM**: May blur edges due to block averaging

4. **Artifacts / Artifacts:**
   - ✓ **SGBM**: Fewer artifacts, smoother transitions
   - ✗ **BM**: More artifacts, discontinuities

### Recommendations / Khuyến nghị

| Scenario / Tình huống | Recommended Method / Phương pháp khuyến nghị |
|----------------------|--------------------------------------------|
| **High quality reconstruction** / Tái tạo chất lượng cao | **SGBM** |
| **Real-time applications** / Ứng dụng thời gian thực | **Block Matching** |
| **Textureless regions** / Vùng không có texture | **SGBM** |
| **Limited computational resources** / Tài nguyên tính toán hạn chế | **Block Matching** |
| **Best overall** / Tốt nhất tổng thể | **SGBM** |

**Conclusion / Kết luận:**
SGBM is clearly superior for most applications, providing significantly better coverage, accuracy, and visual quality. BM should only be used when computational speed is critical.

SGBM rõ ràng vượt trội cho hầu hết các ứng dụng, cung cấp độ phủ, độ chính xác và chất lượng trực quan tốt hơn đáng kể. BM chỉ nên được sử dụng khi tốc độ tính toán là quan trọng.

---

## Part C: Image Stitching for Panorama
## Phần C: Ghép ảnh để tạo panorama

### Overview / Tổng quan

This section compares two feature detection algorithms for panorama stitching:
- **SIFT (Scale-Invariant Feature Transform)**: Robust, accurate, but slower
- **ORB (Oriented FAST and Rotated BRIEF)**: Fast, efficient, but less robust

Phần này so sánh hai thuật toán phát hiện đặc trưng cho ghép panorama:
- **SIFT**: Mạnh mẽ, chính xác, nhưng chậm hơn
- **ORB**: Nhanh, hiệu quả, nhưng ít mạnh mẽ hơn

### Quantitative Evaluation / Đánh giá định lượng

#### Feature Matching Statistics / Thống kê so khớp đặc trưng

| Method / Phương pháp | Total Inliers | Matches per Image Pair | Panorama Size |
|---------------------|---------------|------------------------|---------------|
| **SIFT + BF** | **34** ✓ | 14, 15, 5 | 600×402 |
| **SIFT + FLANN** | **34** ✓ | 14, 15, 5 | 600×402 |
| **ORB + BF** | 26 | 13, 6, 7 | 600×400 |
| **ORB + FLANN** | 26 | 13, 8, 5 | 609×400 |

**Key Observations / Quan sát chính:**
- **SIFT** produces **31% more inliers** (34 vs 26) than ORB, indicating more reliable feature matches
- **SIFT** shows more consistent matching across image pairs
- **FLANN matcher** provides similar results to Brute-Force but is faster for large feature sets
- Both methods successfully create panoramas from 4 overlapping images

**Quan sát chính:**
- **SIFT** tạo ra **nhiều inliers hơn 31%** (34 vs 26) so với ORB, cho thấy các cặp khớp đặc trưng đáng tin cậy hơn
- **SIFT** cho thấy so khớp nhất quán hơn giữa các cặp ảnh
- **FLANN matcher** cung cấp kết quả tương tự Brute-Force nhưng nhanh hơn cho tập đặc trưng lớn
- Cả hai phương pháp đều tạo thành công panorama từ 4 ảnh chồng lấp

### Comparative Analysis / Phân tích so sánh

#### SIFT vs ORB

| Aspect / Khía cạnh | SIFT | ORB |
|-------------------|------|-----|
| **Number of Inliers** | **34** ✓ | 26 |
| **Matching Reliability** / Độ tin cậy so khớp | **High / Cao** ✓ | Moderate / Vừa phải |
| **Computational Speed** / Tốc độ tính toán | Slow / Chậm | **Fast / Nhanh** ✓ |
| **Scale Invariance** / Bất biến tỷ lệ | **Excellent / Xuất sắc** ✓ | Moderate / Vừa phải |
| **Rotation Invariance** / Bất biến xoay | **Excellent / Xuất sắc** ✓ | Good / Tốt |
| **Illumination Robustness** / Tính mạnh mẽ với ánh sáng | **Good / Tốt** ✓ | Moderate / Vừa phải |
| **Memory Usage** / Sử dụng bộ nhớ | High / Cao | **Low / Thấp** ✓ |
| **Descriptor Size** / Kích thước descriptor | 128-D float | **32 bytes binary** ✓ |
| **Real-time Capability** / Khả năng thời gian thực | No / Không | **Yes / Có** ✓ |
| **Licensing** / Bản quyền | Patented / Có bản quyền | **Free / Miễn phí** ✓ |

### Strengths and Weaknesses / Ưu và nhược điểm

#### SIFT (Scale-Invariant Feature Transform)

**Strengths / Ưu điểm:**
- ✓ **High accuracy**: Robust feature detection across scale and rotation
- ✓ **Scale invariance**: Works well with images at different scales
- ✓ **Rotation invariance**: Handles rotated images effectively
- ✓ **Rich descriptors**: 128-dimensional descriptors provide detailed information
- ✓ **Good for complex scenes**: Performs well in textured and complex environments
- ✓ **More inliers**: Typically produces more reliable matches (34 vs 26 in our test)
- ✓ **Better panorama quality**: Smoother seams, better alignment

**Weaknesses / Nhược điểm:**
- ✗ **Computationally expensive**: Slower than ORB, especially for large images
- ✗ **Not real-time**: Too slow for real-time applications
- ✗ **Patented algorithm**: May have licensing restrictions (though open in OpenCV)
- ✗ **Memory intensive**: Requires more memory for descriptors

#### ORB (Oriented FAST and Rotated BRIEF)

**Strengths / Ưu điểm:**
- ✓ **Fast computation**: Much faster than SIFT, suitable for real-time
- ✓ **Free and open**: No licensing restrictions
- ✓ **Rotation invariant**: Handles rotation changes
- ✓ **Low memory usage**: Binary descriptors are compact
- ✓ **Good for mobile devices**: Efficient for resource-constrained devices
- ✓ **Real-time capable**: Fast enough for video processing

**Weaknesses / Nhược điểm:**
- ✗ **Less robust**: More sensitive to scale and illumination changes
- ✗ **Fewer inliers**: Typically produces fewer reliable matches (26 vs 34 in our test)
- ✗ **Less accurate**: May fail in challenging conditions
- ✗ **Binary descriptors**: Less descriptive than SIFT's floating-point descriptors
- ✗ **Sensitive to noise**: Performance degrades with image noise

### Matcher Comparison / So sánh Matcher

#### Brute-Force (BF) vs FLANN

| Aspect / Khía cạnh | Brute-Force | FLANN |
|-------------------|------------|-------|
| **Matching Accuracy** / Độ chính xác so khớp | **Exact / Chính xác** ✓ | Approximate / Xấp xỉ |
| **Speed (small sets)** / Tốc độ (tập nhỏ) | **Fast / Nhanh** ✓ | Moderate / Vừa phải |
| **Speed (large sets)** / Tốc độ (tập lớn) | Slow / Chậm | **Fast / Nhanh** ✓ |
| **Memory Usage** / Sử dụng bộ nhớ | Low / Thấp | **Moderate / Vừa phải** |
| **Implementation** / Triển khai | **Simple / Đơn giản** ✓ | More complex / Phức tạp hơn |

**Key Insight / Hiểu biết chính:**
- For small feature sets (< 1000 features): **Brute-Force** is faster and simpler
- For large feature sets (> 1000 features): **FLANN** is significantly faster
- Both produce similar matching results in our tests (same number of inliers)

**Hiểu biết chính:**
- Đối với tập đặc trưng nhỏ (< 1000 đặc trưng): **Brute-Force** nhanh hơn và đơn giản hơn
- Đối với tập đặc trưng lớn (> 1000 đặc trưng): **FLANN** nhanh hơn đáng kể
- Cả hai đều tạo kết quả so khớp tương tự trong các thử nghiệm của chúng tôi (cùng số inliers)

### Qualitative Visual Inspection / Kiểm tra trực quan định tính

#### Visual Quality Assessment / Đánh giá chất lượng trực quan

1. **Panorama Quality / Chất lượng Panorama:**
   - ✓ **SIFT**: Smoother seams, better alignment, fewer artifacts
   - ✓ **ORB**: Good quality but may show slight misalignments

2. **Seam Quality / Chất lượng đường nối:**
   - ✓ **SIFT**: Invisible or very smooth seams
   - ✓ **ORB**: Generally good but may show visible seams in challenging areas

3. **Alignment Accuracy / Độ chính xác căn chỉnh:**
   - ✓ **SIFT**: Excellent alignment, especially in challenging conditions
   - ✓ **ORB**: Good alignment but may struggle with large scale differences

4. **Feature Matching Visualization / Hiển thị so khớp đặc trưng:**
   - ✓ **SIFT**: More consistent matches across image pairs
   - ✓ **ORB**: Good matches but fewer in challenging regions

### Recommendations / Khuyến nghị

| Scenario / Tình huống | Recommended Method / Phương pháp khuyến nghị |
|----------------------|--------------------------------------------|
| **High quality panoramas** / Panorama chất lượng cao | **SIFT + BF/FLANN** |
| **Real-time applications** / Ứng dụng thời gian thực | **ORB + FLANN** |
| **Large scale differences** / Khác biệt tỷ lệ lớn | **SIFT** |
| **Mobile/embedded devices** / Thiết bị di động/nhúng | **ORB** |
| **Complex scenes** / Cảnh phức tạp | **SIFT** |
| **Simple scenes, speed critical** / Cảnh đơn giản, tốc độ quan trọng | **ORB** |
| **Best overall quality** / Chất lượng tổng thể tốt nhất | **SIFT + FLANN** |

**Conclusion / Kết luận:**
SIFT is preferred when accuracy and robustness are critical, producing 31% more inliers and better visual quality. ORB is suitable for real-time applications or when computational resources are limited.

SIFT được ưa chuộng khi độ chính xác và tính mạnh mẽ là quan trọng, tạo ra nhiều inliers hơn 31% và chất lượng trực quan tốt hơn. ORB phù hợp cho ứng dụng thời gian thực hoặc khi tài nguyên tính toán hạn chế.

---

## Overall Project Summary
## Tóm tắt tổng thể dự án

### Key Findings / Phát hiện chính

1. **Part A - Image Filtering / Phần A - Lọc ảnh:**
   - **Best method**: Gaussian Filter (σ=1) with PSNR of 30.97 dB
   - **Best for salt-pepper noise**: Median Filter
   - **Worst for noise removal**: Laplacian Sharpening (should be used post-processing only)

2. **Part B - 3D Reconstruction / Phần B - Tái tạo 3D:**
   - **Best method**: SGBM with 51.30% coverage vs 2.05% for BM
   - **SGBM is 25x better** in terms of coverage
   - **BM only suitable** for real-time applications with limited resources

3. **Part C - Image Stitching / Phần C - Ghép ảnh:**
   - **Best method**: SIFT with 34 inliers vs 26 for ORB (31% more)
   - **SIFT provides better quality** panoramas with smoother seams
   - **ORB suitable** for real-time or resource-constrained applications

### General Recommendations / Khuyến nghị chung

| Task / Nhiệm vụ | Best Quality / Chất lượng tốt nhất | Best Speed / Tốc độ tốt nhất |
|----------------|----------------------------------|----------------------------|
| **Noise Removal** / Loại bỏ nhiễu | Gaussian Filter (σ=1) | Mean Filter |
| **3D Reconstruction** / Tái tạo 3D | SGBM | Block Matching |
| **Panorama Stitching** / Ghép panorama | SIFT + FLANN | ORB + FLANN |

### Trade-offs / Sự đánh đổi

All three parts demonstrate the classic **quality vs speed** trade-off:
- **Higher quality methods** (Gaussian, SGBM, SIFT) provide better results but are computationally expensive
- **Faster methods** (Mean, BM, ORB) are suitable for real-time applications but may sacrifice quality

Cả ba phần đều thể hiện sự đánh đổi cổ điển **chất lượng vs tốc độ**:
- **Phương pháp chất lượng cao hơn** (Gaussian, SGBM, SIFT) cung cấp kết quả tốt hơn nhưng tốn tính toán
- **Phương pháp nhanh hơn** (Mean, BM, ORB) phù hợp cho ứng dụng thời gian thực nhưng có thể hy sinh chất lượng

---

## References / Tài liệu tham khảo

- OpenCV Documentation: https://docs.opencv.org/
- Computer Vision: Algorithms and Applications (Richard Szeliski)
- Multiple View Geometry in Computer Vision (Hartley & Zisserman)

---

*Report generated from experimental results*
*Báo cáo được tạo từ kết quả thực nghiệm*

