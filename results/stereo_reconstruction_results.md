# Stereo 3D Reconstruction Results
# Kết quả tái tạo 3D stereo

## Disparity Algorithm Comparison / So sánh thuật toán Disparity

### Statistics / Thống kê

| Metric | Block Matching | SGBM |
|--------|---------------|------|
| Mean Disparity | 606.60 | 30.78 |
| Std Disparity | 130.56 | 14.29 |
| Min Disparity | 9.00 | 0.56 |
| Max Disparity | 1008.00 | 63.00 |
| Valid Pixels | 6309 | 157590 |
| Coverage (%) | 2.05 | 51.30 |

## Analysis / Phân tích

### Block Matching (BM)

#### Strengths / Ưu điểm:
- **Fast computation** / Tính toán nhanh: Simple algorithm, efficient implementation
- **Low memory usage** / Sử dụng bộ nhớ thấp: Only requires local window comparisons
- **Good for textured regions** / Tốt cho vùng có texture: Works well when there is sufficient texture
- **Simple to implement** / Dễ triển khai: Straightforward block comparison approach

#### Weaknesses / Nhược điểm:
- **Sensitive to noise** / Nhạy cảm với nhiễu: Can produce noisy disparity maps
- **Poor in textureless regions** / Kém ở vùng không có texture: Struggles with uniform areas
- **Discrete disparity values** / Giá trị disparity rời rạc: Limited to integer pixel shifts
- **No global consistency** / Không có tính nhất quán toàn cục: Each pixel processed independently
- **Occlusion handling** / Xử lý occlusion: Limited ability to handle occluded regions

### Semi-Global Block Matching (SGBM)

#### Strengths / Ưu điểm:
- **Better accuracy** / Độ chính xác tốt hơn: Multiple optimization paths improve results
- **Smoother disparity maps** / Bản đồ disparity mịn hơn: Global consistency through path aggregation
- **Better in textureless regions** / Tốt hơn ở vùng không có texture: Path-based optimization helps
- **Sub-pixel accuracy** / Độ chính xác dưới pixel: Can achieve sub-pixel disparity estimation
- **Occlusion handling** / Xử lý occlusion: Better handling of occluded areas through consistency checks

#### Weaknesses / Nhược điểm:
- **Slower computation** / Tính toán chậm hơn: Multiple path optimizations increase computation time
- **Higher memory usage** / Sử dụng bộ nhớ cao hơn: Requires storing costs for multiple paths
- **More parameters to tune** / Nhiều tham số cần điều chỉnh: P1, P2, uniqueness ratio, etc.
- **Still sensitive to noise** / Vẫn nhạy cảm với nhiễu: Can be affected by image noise

## Qualitative Comparison / So sánh định tính

### Visual Inspection / Kiểm tra trực quan

1. **Smoothness** / Độ mịn:
   - SGBM typically produces smoother disparity maps with fewer artifacts
   - SGBM thường tạo bản đồ disparity mịn hơn với ít artifacts hơn
   - BM may show more noise and discontinuities
   - BM có thể hiển thị nhiều nhiễu và gián đoạn hơn

2. **Edge preservation** / Bảo tồn cạnh:
   - SGBM better preserves object boundaries
   - SGBM bảo tồn ranh giới đối tượng tốt hơn
   - BM may blur edges due to block averaging
   - BM có thể làm mờ cạnh do trung bình khối

3. **Coverage** / Độ phủ:
   - SGBM often provides better coverage in textureless regions
   - SGBM thường cung cấp độ phủ tốt hơn ở vùng không có texture
   - BM may leave more holes in uniform areas
   - BM có thể để lại nhiều lỗ hơn ở vùng đồng đều

## Quantitative Comparison / So sánh định lượng

Based on the computed statistics:
- **Mean disparity**: Indicates average depth estimation
- **Std disparity**: Shows consistency (lower is better for smooth surfaces)
- **Coverage**: Percentage of valid disparity values (higher is better)

Dựa trên thống kê đã tính:
- **Mean disparity**: Cho biết ước tính độ sâu trung bình
- **Std disparity**: Cho thấy tính nhất quán (thấp hơn tốt hơn cho bề mặt mịn)
- **Coverage**: Phần trăm giá trị disparity hợp lệ (cao hơn tốt hơn)

## Conclusion / Kết luận

For most applications:
- **SGBM is preferred** when accuracy and smoothness are important
- **SGBM được ưa chuộng** khi độ chính xác và độ mịn quan trọng
- **BM is suitable** for real-time applications or when computational resources are limited
- **BM phù hợp** cho ứng dụng thời gian thực hoặc khi tài nguyên tính toán hạn chế

The choice depends on the specific requirements:
- Real-time performance → BM
- High quality → SGBM
- Balanced approach → SGBM with optimized parameters

Lựa chọn phụ thuộc vào yêu cầu cụ thể:
- Hiệu suất thời gian thực → BM
- Chất lượng cao → SGBM
- Cách tiếp cận cân bằng → SGBM với tham số tối ưu

## Images / Hình ảnh

### Disparity Maps / Bản đồ Disparity
![Disparity Comparison](disparity_comparison.png)

### Epipolar Lines / Đường Epipolar
![Epipolar Lines](epipolar_lines.png)

### Point Clouds / Đám mây điểm
![Point Cloud BM](pointcloud_bm_view.png)
![Point Cloud SGBM](pointcloud_sgbm_view.png)

*Note: Insert additional images here / Chèn thêm hình ảnh ở đây*
