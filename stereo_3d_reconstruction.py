"""
3D Reconstruction from Stereo Images
Tái tạo 3D từ ảnh stereo

This script performs 3D reconstruction from stereo image pairs:
- Computes disparity maps using Block Matching and SGBM algorithms
- Reconstructs 3D point cloud from disparity
- Estimates fundamental matrix and draws epipolar lines
- Visualizes results using OpenCV and Open3D

Script này thực hiện tái tạo 3D từ cặp ảnh stereo:
- Tính toán bản đồ disparity bằng thuật toán Block Matching và SGBM
- Tái tạo đám mây điểm 3D từ disparity
- Ước tính ma trận cơ bản và vẽ đường epipolar
- Hiển thị kết quả bằng OpenCV và Open3D
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
import open3d as o3d
import os
import sys
from urllib.request import urlretrieve
import zipfile

# Fix encoding for Windows console
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass

def download_stereo_images():
    """
    Download or create sample stereo images
    Tải hoặc tạo ảnh stereo mẫu
    """
    left_path = "stereo_left.png"
    right_path = "stereo_right.png"
    
    if not os.path.exists(left_path) or not os.path.exists(right_path):
        print("Creating synthetic stereo images...")
        # Create synthetic stereo pair with known disparity
        height, width = 480, 640
        
        # Create a textured pattern
        left_img = np.zeros((height, width), dtype=np.uint8)
        right_img = np.zeros((height, width), dtype=np.uint8)
        
        # Add some geometric patterns
        for i in range(0, height, 40):
            left_img[i:i+20, :] = 255
            right_img[i:i+20, :] = 255
        
        for j in range(0, width, 40):
            left_img[:, j:j+20] = 255
            right_img[:, j:j+20] = 255
        
        # Add circular objects with known disparity
        center_y, center_x = height // 2, width // 2
        radius = 80
        
        # Left image: circle at center
        y, x = np.ogrid[:height, :width]
        mask_left = (x - center_x)**2 + (y - center_y)**2 <= radius**2
        left_img[mask_left] = 180
        
        # Right image: circle shifted (disparity = 30 pixels)
        disparity = 30
        mask_right = (x - (center_x - disparity))**2 + (y - center_y)**2 <= radius**2
        right_img[mask_right] = 180
        
        # Add noise for realism
        noise_left = np.random.normal(0, 10, left_img.shape)
        noise_right = np.random.normal(0, 10, right_img.shape)
        left_img = np.clip(left_img.astype(np.float32) + noise_left, 0, 255).astype(np.uint8)
        right_img = np.clip(right_img.astype(np.float32) + noise_right, 0, 255).astype(np.uint8)
        
        cv2.imwrite(left_path, left_img)
        cv2.imwrite(right_path, right_img)
        print(f"Created synthetic stereo images: {left_path}, {right_path}")
    
    return left_path, right_path

def compute_disparity_bm(left_img, right_img, num_disparities=64, block_size=15):
    """
    Compute disparity map using Block Matching (BM) algorithm
    Tính toán bản đồ disparity bằng thuật toán Block Matching (BM)
    
    Block Matching is a local stereo matching algorithm that:
    - Compares small blocks of pixels between left and right images
    - Finds the best matching block by minimizing a cost function (usually SAD or SSD)
    - The horizontal shift (disparity) is proportional to depth
    
    Block Matching là thuật toán stereo matching cục bộ:
    - So sánh các khối pixel nhỏ giữa ảnh trái và phải
    - Tìm khối khớp tốt nhất bằng cách tối thiểu hóa hàm chi phí (thường là SAD hoặc SSD)
    - Độ dịch ngang (disparity) tỷ lệ với độ sâu
    
    Args:
        left_img: Left stereo image / Ảnh stereo trái
        right_img: Right stereo image / Ảnh stereo phải
        num_disparities: Number of disparity levels / Số mức disparity
        block_size: Size of matching block / Kích thước khối so khớp
    
    Returns:
        Disparity map / Bản đồ disparity
    """
    stereo = cv2.StereoBM_create(numDisparities=num_disparities, blockSize=block_size)
    disparity = stereo.compute(left_img, right_img)
    # Normalize for visualization
    disparity_normalized = cv2.normalize(disparity, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
    return disparity, disparity_normalized

def compute_disparity_sgbm(left_img, right_img, num_disparities=64, block_size=3):
    """
    Compute disparity map using Semi-Global Block Matching (SGBM) algorithm
    Tính toán bản đồ disparity bằng thuật toán Semi-Global Block Matching (SGBM)
    
    SGBM is an improved version of Block Matching that:
    - Uses multiple 1D optimization paths (typically 8 or 16 directions)
    - Aggregates costs along these paths to reduce ambiguity
    - Provides smoother and more accurate results than basic BM
    - Better handles textureless regions and occlusions
    
    SGBM là phiên bản cải tiến của Block Matching:
    - Sử dụng nhiều đường tối ưu 1D (thường 8 hoặc 16 hướng)
    - Tổng hợp chi phí dọc theo các đường này để giảm sự mơ hồ
    - Cho kết quả mịn và chính xác hơn BM cơ bản
    - Xử lý tốt hơn các vùng không có texture và occlusion
    
    Args:
        left_img: Left stereo image / Ảnh stereo trái
        right_img: Right stereo image / Ảnh stereo phải
        num_disparities: Number of disparity levels / Số mức disparity
        block_size: Size of matching block / Kích thước khối so khớp
    
    Returns:
        Disparity map / Bản đồ disparity
    """
    # Create SGBM matcher
    stereo = cv2.StereoSGBM_create(
        minDisparity=0,
        numDisparities=num_disparities,
        blockSize=block_size,
        P1=8 * 3 * block_size ** 2,  # Penalty for small disparity changes
        P2=32 * 3 * block_size ** 2,  # Penalty for large disparity changes
        disp12MaxDiff=1,
        uniquenessRatio=10,
        speckleWindowSize=100,
        speckleRange=32,
        preFilterCap=63,
        mode=cv2.STEREO_SGBM_MODE_SGBM_3WAY
    )
    
    disparity = stereo.compute(left_img, right_img)
    # Convert to float and scale
    disparity = disparity.astype(np.float32) / 16.0
    # Normalize for visualization
    disparity_normalized = cv2.normalize(disparity, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
    return disparity, disparity_normalized

def disparity_to_pointcloud(disparity, left_img, focal_length=None, baseline=None, Q=None):
    """
    Convert disparity map to 3D point cloud
    Chuyển đổi bản đồ disparity thành đám mây điểm 3D
    
    If Q matrix is provided, use reprojectImageTo3D.
    Otherwise, use simple triangulation with focal length and baseline.
    
    Nếu có ma trận Q, sử dụng reprojectImageTo3D.
    Ngược lại, sử dụng tam giác hóa đơn giản với focal length và baseline.
    
    Args:
        disparity: Disparity map / Bản đồ disparity
        left_img: Left image (for colors) / Ảnh trái (để lấy màu)
        focal_length: Focal length in pixels / Tiêu cự tính bằng pixel
        baseline: Baseline distance between cameras / Khoảng cách baseline giữa camera
        Q: Disparity-to-depth mapping matrix / Ma trận ánh xạ disparity sang độ sâu
    
    Returns:
        Open3D point cloud / Đám mây điểm Open3D
    """
    # Default parameters if not provided
    if focal_length is None:
        focal_length = left_img.shape[1] * 0.7  # Approximate focal length
    if baseline is None:
        baseline = 0.1  # 10cm baseline (in meters)
    
    height, width = disparity.shape
    
    # Create point cloud
    points = []
    colors = []
    
    # Convert left image to color if grayscale
    if len(left_img.shape) == 2:
        left_color = cv2.cvtColor(left_img, cv2.COLOR_GRAY2RGB)
    else:
        left_color = left_img
    
    # Convert disparity to float if needed
    if disparity.dtype != np.float32:
        disparity_float = disparity.astype(np.float32)
    else:
        disparity_float = disparity
    
    # If Q matrix is provided, use OpenCV's reprojectImageTo3D
    if Q is not None:
        points_3d = cv2.reprojectImageTo3D(disparity_float, Q)
        mask = disparity_float > disparity_float.min()
        
        points = points_3d[mask].reshape(-1, 3)
        colors = left_color[mask].reshape(-1, 3) / 255.0
    else:
        # Simple triangulation
        cx = width / 2.0
        cy = height / 2.0
        
        for y in range(0, height, 2):  # Subsample for performance
            for x in range(0, width, 2):
                d = disparity_float[y, x]
                if d > 0:
                    # Calculate depth: Z = (f * B) / d
                    depth = (focal_length * baseline) / d
                    
                    # Calculate 3D coordinates
                    X = (x - cx) * depth / focal_length
                    Y = (y - cy) * depth / focal_length
                    Z = depth
                    
                    points.append([X, Y, Z])
                    colors.append(left_color[y, x] / 255.0)
        
        points = np.array(points)
        colors = np.array(colors)
    
    # Create Open3D point cloud
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points)
    pcd.colors = o3d.utility.Vector3dVector(colors)
    
    return pcd

def estimate_fundamental_matrix(left_pts, right_pts):
    """
    Estimate fundamental matrix from point correspondences
    Ước tính ma trận cơ bản từ các điểm tương ứng
    
    The fundamental matrix F relates corresponding points in two images:
    x'^T * F * x = 0
    where x and x' are corresponding points in left and right images.
    
    Ma trận cơ bản F liên hệ các điểm tương ứng trong hai ảnh:
    x'^T * F * x = 0
    trong đó x và x' là các điểm tương ứng trong ảnh trái và phải.
    
    Args:
        left_pts: Points in left image / Điểm trong ảnh trái
        right_pts: Corresponding points in right image / Điểm tương ứng trong ảnh phải
    
    Returns:
        Fundamental matrix / Ma trận cơ bản
    """
    F, mask = cv2.findFundamentalMat(left_pts, right_pts, 
                                     cv2.FM_RANSAC, 
                                     3.0, 0.99)
    return F, mask

def draw_epipolar_lines(img1, img2, F, pts1, pts2):
    """
    Draw epipolar lines on stereo images
    Vẽ đường epipolar trên ảnh stereo
    
    Epipolar lines are lines in one image along which corresponding points
    in the other image must lie. They are defined by the fundamental matrix.
    
    Đường epipolar là các đường trong một ảnh mà các điểm tương ứng
    trong ảnh kia phải nằm trên đó. Chúng được xác định bởi ma trận cơ bản.
    
    Args:
        img1: First image / Ảnh thứ nhất
        img2: Second image / Ảnh thứ hai
        F: Fundamental matrix / Ma trận cơ bản
        pts1: Points in first image / Điểm trong ảnh thứ nhất
        pts2: Points in second image / Điểm trong ảnh thứ hai
    
    Returns:
        Images with epipolar lines drawn / Ảnh có vẽ đường epipolar
    """
    # Convert to color if grayscale
    if len(img1.shape) == 2:
        img1_color = cv2.cvtColor(img1, cv2.COLOR_GRAY2BGR)
    else:
        img1_color = img1.copy()
    
    if len(img2.shape) == 2:
        img2_color = cv2.cvtColor(img2, cv2.COLOR_GRAY2BGR)
    else:
        img2_color = img2.copy()
    
    # Draw points
    for pt in pts1:
        cv2.circle(img1_color, tuple(pt.astype(int)), 5, (0, 255, 0), -1)
    
    for pt in pts2:
        cv2.circle(img2_color, tuple(pt.astype(int)), 5, (0, 255, 0), -1)
    
    # Compute epipolar lines
    lines1 = cv2.computeCorrespondEpilines(pts2.reshape(-1, 1, 2), 2, F)
    lines1 = lines1.reshape(-1, 3)
    
    lines2 = cv2.computeCorrespondEpilines(pts1.reshape(-1, 1, 2), 1, F)
    lines2 = lines2.reshape(-1, 3)
    
    # Draw epipolar lines
    h, w = img1.shape[:2]
    for line in lines1:
        x0, y0 = map(int, [0, -line[2] / line[1]])
        x1, y1 = map(int, [w, -(line[2] + line[0] * w) / line[1]])
        cv2.line(img1_color, (x0, y0), (x1, y1), (255, 0, 0), 1)
    
    for line in lines2:
        x0, y0 = map(int, [0, -line[2] / line[1]])
        x1, y1 = map(int, [w, -(line[2] + line[0] * w) / line[1]])
        cv2.line(img2_color, (x0, y0), (x1, y1), (255, 0, 0), 1)
    
    return img1_color, img2_color

def extract_keypoints_and_matches(left_img, right_img, max_points=50):
    """
    Extract keypoints and matches for fundamental matrix estimation
    Trích xuất keypoints và matches để ước tính ma trận cơ bản
    
    Args:
        left_img: Left image / Ảnh trái
        right_img: Right image / Ảnh phải
        max_points: Maximum number of points / Số điểm tối đa
    
    Returns:
        Left and right points / Điểm trái và phải
    """
    # Use ORB detector
    orb = cv2.ORB_create(nfeatures=max_points)
    
    # Find keypoints and descriptors
    kp1, des1 = orb.detectAndCompute(left_img, None)
    kp2, des2 = orb.detectAndCompute(right_img, None)
    
    if des1 is None or des2 is None or len(des1) < 8 or len(des2) < 8:
        # Fallback: use grid-based points
        h, w = left_img.shape[:2]
        step = 50
        pts1 = []
        pts2 = []
        for y in range(step, h - step, step):
            for x in range(step, w - step, step):
                pts1.append([x, y])
                # Approximate corresponding point (shifted by estimated disparity)
                pts2.append([x - 30, y])  # Rough estimate
        return np.array(pts1, dtype=np.float32), np.array(pts2, dtype=np.float32)
    
    # Match descriptors
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = bf.match(des1, des2)
    matches = sorted(matches, key=lambda x: x.distance)[:max_points]
    
    # Extract matched points
    pts1 = np.float32([kp1[m.queryIdx].pt for m in matches])
    pts2 = np.float32([kp2[m.trainIdx].pt for m in matches])
    
    return pts1, pts2

def visualize_disparity_comparison(disparity_bm, disparity_sgbm, save_path):
    """
    Visualize comparison of disparity maps
    Hiển thị so sánh các bản đồ disparity
    
    Args:
        disparity_bm: Block Matching disparity / Disparity Block Matching
        disparity_sgbm: SGBM disparity / Disparity SGBM
        save_path: Path to save figure / Đường dẫn lưu hình
    """
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    
    axes[0].imshow(disparity_bm, cmap='jet')
    axes[0].set_title('Block Matching Disparity', fontsize=14, fontweight='bold')
    axes[0].axis('off')
    
    axes[1].imshow(disparity_sgbm, cmap='jet')
    axes[1].set_title('SGBM Disparity', fontsize=14, fontweight='bold')
    axes[1].axis('off')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Disparity comparison saved to: {save_path}")
    plt.close()

def calculate_disparity_statistics(disparity, name):
    """
    Calculate statistics for disparity map
    Tính toán thống kê cho bản đồ disparity
    
    Args:
        disparity: Disparity map / Bản đồ disparity
        name: Name of method / Tên phương pháp
    
    Returns:
        Dictionary of statistics / Từ điển thống kê
    """
    # Convert to float and remove invalid values
    if disparity.dtype != np.float32:
        disp_float = disparity.astype(np.float32)
    else:
        disp_float = disparity.copy()
    
    # Remove invalid disparities (typically 0 or negative)
    valid_mask = disp_float > 0
    valid_disparities = disp_float[valid_mask]
    
    if len(valid_disparities) == 0:
        return {
            'mean': 0,
            'std': 0,
            'min': 0,
            'max': 0,
            'valid_pixels': 0,
            'coverage': 0
        }
    
    stats = {
        'mean': np.mean(valid_disparities),
        'std': np.std(valid_disparities),
        'min': np.min(valid_disparities),
        'max': np.max(valid_disparities),
        'valid_pixels': len(valid_disparities),
        'coverage': len(valid_disparities) / disparity.size * 100
    }
    
    return stats

def main():
    """
    Main function to run stereo 3D reconstruction
    Hàm chính để chạy tái tạo 3D stereo
    """
    # Create results directory
    os.makedirs('results', exist_ok=True)
    
    # Load or create stereo images
    print("Loading stereo images...")
    left_path, right_path = download_stereo_images()
    
    left_img = cv2.imread(left_path, cv2.IMREAD_GRAYSCALE)
    right_img = cv2.imread(right_path, cv2.IMREAD_GRAYSCALE)
    
    if left_img is None or right_img is None:
        print(f"Error: Could not load stereo images from {left_path}, {right_path}")
        return
    
    print(f"Images loaded: {left_img.shape}")
    
    # Compute disparity maps
    print("\nComputing disparity maps...")
    
    # Block Matching
    print("  - Block Matching...")
    disparity_bm, disparity_bm_norm = compute_disparity_bm(left_img, right_img, 
                                                           num_disparities=64, 
                                                           block_size=15)
    
    # SGBM
    print("  - SGBM...")
    disparity_sgbm, disparity_sgbm_norm = compute_disparity_sgbm(left_img, right_img,
                                                                 num_disparities=64,
                                                                 block_size=3)
    
    # Save disparity maps
    print("\nSaving disparity maps...")
    cv2.imwrite('results/disparity_bm.png', disparity_bm_norm)
    print("Saved: results/disparity_bm.png")
    
    cv2.imwrite('results/disparity_sgbm.png', disparity_sgbm_norm)
    print("Saved: results/disparity_sgbm.png")
    
    # Create comparison visualization
    visualize_disparity_comparison(disparity_bm_norm, disparity_sgbm_norm,
                                  'results/disparity_comparison.png')
    
    # Calculate statistics
    print("\nCalculating disparity statistics...")
    stats_bm = calculate_disparity_statistics(disparity_bm, "Block Matching")
    stats_sgbm = calculate_disparity_statistics(disparity_sgbm, "SGBM")
    
    # Reconstruct 3D point clouds
    print("\nReconstructing 3D point clouds...")
    
    # For BM, convert to float
    if disparity_bm.dtype != np.float32:
        disparity_bm_float = disparity_bm.astype(np.float32)
    else:
        disparity_bm_float = disparity_bm
    
    # Convert SGBM disparity (already float)
    pcd_bm = disparity_to_pointcloud(disparity_bm_float, left_img)
    pcd_sgbm = disparity_to_pointcloud(disparity_sgbm, left_img)
    
    # Save point clouds
    print("Saving point clouds...")
    o3d.io.write_point_cloud('results/pointcloud_bm.ply', pcd_bm)
    print("Saved: results/pointcloud_bm.ply")
    
    o3d.io.write_point_cloud('results/pointcloud_sgbm.ply', pcd_sgbm)
    print("Saved: results/pointcloud_sgbm.ply")
    
    # Visualize point clouds (save as images)
    print("Visualizing point clouds...")
    vis_bm = o3d.visualization.Visualizer()
    vis_bm.create_window(visible=False)
    vis_bm.add_geometry(pcd_bm)
    vis_bm.update_geometry(pcd_bm)
    vis_bm.poll_events()
    vis_bm.update_renderer()
    vis_bm.capture_screen_image('results/pointcloud_bm_view.png')
    vis_bm.destroy_window()
    print("Saved: results/pointcloud_bm_view.png")
    
    vis_sgbm = o3d.visualization.Visualizer()
    vis_sgbm.create_window(visible=False)
    vis_sgbm.add_geometry(pcd_sgbm)
    vis_sgbm.update_geometry(pcd_sgbm)
    vis_sgbm.poll_events()
    vis_sgbm.update_renderer()
    vis_sgbm.capture_screen_image('results/pointcloud_sgbm_view.png')
    vis_sgbm.destroy_window()
    print("Saved: results/pointcloud_sgbm_view.png")
    
    # Estimate fundamental matrix and draw epipolar lines
    print("\nEstimating fundamental matrix...")
    pts1, pts2 = extract_keypoints_and_matches(left_img, right_img, max_points=50)
    
    if len(pts1) >= 8 and len(pts2) >= 8:
        F, mask = estimate_fundamental_matrix(pts1, pts2)
        
        # Filter points using mask
        pts1_filtered = pts1[mask.ravel() == 1]
        pts2_filtered = pts2[mask.ravel() == 1]
        
        print(f"Fundamental matrix estimated from {len(pts1_filtered)} point correspondences")
        
        # Draw epipolar lines
        left_epi, right_epi = draw_epipolar_lines(left_img, right_img, F, 
                                                   pts1_filtered, pts2_filtered)
        
        # Save epipolar line images
        cv2.imwrite('results/epipolar_left.png', left_epi)
        print("Saved: results/epipolar_left.png")
        
        cv2.imwrite('results/epipolar_right.png', right_epi)
        print("Saved: results/epipolar_right.png")
        
        # Create side-by-side epipolar visualization
        epi_combined = np.hstack([left_epi, right_epi])
        cv2.imwrite('results/epipolar_lines.png', epi_combined)
        print("Saved: results/epipolar_lines.png")
    else:
        print("Warning: Not enough point correspondences for fundamental matrix estimation")
    
    # Print comparison table
    print("\n" + "="*80)
    print("DISPARITY ALGORITHM COMPARISON / SO SANH THUAT TOAN DISPARITY")
    print("="*80)
    print(f"{'Metric':<30} {'Block Matching':<25} {'SGBM':<25}")
    print("-"*80)
    print(f"{'Mean Disparity':<30} {stats_bm['mean']:<25.2f} {stats_sgbm['mean']:<25.2f}")
    print(f"{'Std Disparity':<30} {stats_bm['std']:<25.2f} {stats_sgbm['std']:<25.2f}")
    print(f"{'Min Disparity':<30} {stats_bm['min']:<25.2f} {stats_sgbm['min']:<25.2f}")
    print(f"{'Max Disparity':<30} {stats_bm['max']:<25.2f} {stats_sgbm['max']:<25.2f}")
    print(f"{'Valid Pixels':<30} {stats_bm['valid_pixels']:<25} {stats_sgbm['valid_pixels']:<25}")
    print(f"{'Coverage (%)':<30} {stats_bm['coverage']:<25.2f} {stats_sgbm['coverage']:<25.2f}")
    print("="*80)
    
    # Create detailed comparison report
    markdown_content = """# Stereo 3D Reconstruction Results
# Kết quả tái tạo 3D stereo

## Disparity Algorithm Comparison / So sánh thuật toán Disparity

### Statistics / Thống kê

| Metric | Block Matching | SGBM |
|--------|---------------|------|
| Mean Disparity | {:.2f} | {:.2f} |
| Std Disparity | {:.2f} | {:.2f} |
| Min Disparity | {:.2f} | {:.2f} |
| Max Disparity | {:.2f} | {:.2f} |
| Valid Pixels | {} | {} |
| Coverage (%) | {:.2f} | {:.2f} |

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
""".format(
        stats_bm['mean'], stats_sgbm['mean'],
        stats_bm['std'], stats_sgbm['std'],
        stats_bm['min'], stats_sgbm['min'],
        stats_bm['max'], stats_sgbm['max'],
        stats_bm['valid_pixels'], stats_sgbm['valid_pixels'],
        stats_bm['coverage'], stats_sgbm['coverage']
    )
    
    with open('results/stereo_reconstruction_results.md', 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print("\nDetailed results saved to: results/stereo_reconstruction_results.md")
    try:
        print("\nProcessing complete! / Xu ly hoan tat!")
    except:
        print("\nProcessing complete!")

if __name__ == "__main__":
    main()

