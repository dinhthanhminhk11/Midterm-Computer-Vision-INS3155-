"""
Image Stitching for Panorama Creation
Ghép ảnh để tạo panorama

This script creates panoramas from multiple overlapping images:
- Detects features using SIFT and ORB (compares both)
- Matches features with Brute-Force and FLANN matchers
- Estimates homography matrix using RANSAC
- Warps and blends images to create panorama
- Visualizes matched keypoints and final result

Script này tạo panorama từ nhiều ảnh chồng lấp:
- Phát hiện đặc trưng bằng SIFT và ORB (so sánh cả hai)
- So khớp đặc trưng bằng Brute-Force và FLANN matcher
- Ước tính ma trận homography bằng RANSAC
- Biến dạng và pha trộn ảnh để tạo panorama
- Hiển thị keypoints đã khớp và kết quả cuối cùng
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import sys
from urllib.request import urlretrieve

# Fix encoding for Windows console
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass

def create_synthetic_panorama_images():
    """
    Create synthetic overlapping images for panorama stitching
    Tạo ảnh chồng lấp tổng hợp để ghép panorama
    
    Returns:
        List of image file paths / Danh sách đường dẫn ảnh
    """
    image_paths = []
    num_images = 4
    height, width = 400, 600
    
    # Create a base pattern that will be shifted
    base_pattern = np.zeros((height, width, 3), dtype=np.uint8)
    
    # Add some patterns
    for i in range(0, height, 40):
        base_pattern[i:i+20, :] = [100, 150, 200]
    
    for j in range(0, width, 40):
        base_pattern[:, j:j+20] = [200, 100, 150]
    
    # Add circular objects
    center_y, center_x = height // 2, width // 2
    y, x = np.ogrid[:height, :width]
    mask = (x - center_x)**2 + (y - center_y)**2 <= 50**2
    base_pattern[mask] = [255, 255, 0]
    
    # Create 4 overlapping images
    overlap_ratio = 0.3  # 30% overlap
    shift_per_image = int(width * (1 - overlap_ratio))
    
    for i in range(num_images):
        start_x = i * shift_per_image
        end_x = start_x + width
        
        # Extract or create shifted pattern
        if end_x <= width:
            img = base_pattern[:, start_x:end_x].copy()
        else:
            # Create extended pattern
            extended_width = end_x
            extended_pattern = np.zeros((height, extended_width, 3), dtype=np.uint8)
            
            # Copy base pattern multiple times
            for j in range(0, extended_width, width):
                end_copy = min(j + width, extended_width)
                copy_width = end_copy - j
                extended_pattern[:, j:end_copy] = base_pattern[:, :copy_width]
            
            img = extended_pattern[:, start_x:end_x].copy()
        
        # Add some variation and noise
        noise = np.random.normal(0, 10, img.shape)
        img = np.clip(img.astype(np.float32) + noise, 0, 255).astype(np.uint8)
        
        # Add slight brightness variation
        brightness = 1.0 + (i - num_images/2) * 0.1
        img = np.clip(img * brightness, 0, 255).astype(np.uint8)
        
        filename = f"panorama_img_{i+1}.png"
        cv2.imwrite(filename, img)
        image_paths.append(filename)
        print(f"Created: {filename}")
    
    return image_paths

def detect_features_sift(image):
    """
    Detect features using SIFT (Scale-Invariant Feature Transform)
    Phát hiện đặc trưng bằng SIFT
    
    SIFT is a feature detection algorithm that:
    - Detects keypoints at multiple scales using Difference of Gaussians
    - Computes orientation-invariant descriptors
    - Provides robust matching across scale and rotation changes
    - More accurate but computationally expensive
    
    SIFT là thuật toán phát hiện đặc trưng:
    - Phát hiện keypoints ở nhiều tỷ lệ sử dụng Difference of Gaussians
    - Tính toán descriptors bất biến với hướng
    - Cung cấp so khớp mạnh mẽ qua thay đổi tỷ lệ và xoay
    - Chính xác hơn nhưng tốn tính toán
    
    Args:
        image: Input image / Ảnh đầu vào
    
    Returns:
        Keypoints and descriptors / Keypoints và descriptors
    """
    sift = cv2.SIFT_create(nfeatures=1000)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
    keypoints, descriptors = sift.detectAndCompute(gray, None)
    return keypoints, descriptors

def detect_features_orb(image):
    """
    Detect features using ORB (Oriented FAST and Rotated BRIEF)
    Phát hiện đặc trưng bằng ORB
    
    ORB is a fast feature detector that:
    - Uses FAST for keypoint detection
    - Uses BRIEF for descriptor computation
    - Provides rotation invariance
    - Much faster than SIFT but less robust
    
    ORB là bộ phát hiện đặc trưng nhanh:
    - Sử dụng FAST để phát hiện keypoint
    - Sử dụng BRIEF để tính toán descriptor
    - Cung cấp tính bất biến với xoay
    - Nhanh hơn SIFT nhiều nhưng ít mạnh mẽ hơn
    
    Args:
        image: Input image / Ảnh đầu vào
    
    Returns:
        Keypoints and descriptors / Keypoints và descriptors
    """
    orb = cv2.ORB_create(nfeatures=1000)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
    keypoints, descriptors = orb.detectAndCompute(gray, None)
    return keypoints, descriptors

def match_features_bf(desc1, desc2, detector_type='SIFT'):
    """
    Match features using Brute-Force matcher
    So khớp đặc trưng bằng Brute-Force matcher
    
    Args:
        desc1: Descriptors from first image / Descriptors từ ảnh đầu tiên
        desc2: Descriptors from second image / Descriptors từ ảnh thứ hai
        detector_type: Type of detector ('SIFT' or 'ORB') / Loại detector
    
    Returns:
        Matches / Các cặp khớp
    """
    if detector_type == 'SIFT':
        matcher = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
    else:  # ORB
        matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=False)
    
    # Use ratio test for better matches
    matches = matcher.knnMatch(desc1, desc2, k=2)
    
    # Apply Lowe's ratio test
    good_matches = []
    for match_pair in matches:
        if len(match_pair) == 2:
            m, n = match_pair
            if m.distance < 0.75 * n.distance:
                good_matches.append(m)
    
    return good_matches

def match_features_flann(desc1, desc2, detector_type='SIFT'):
    """
    Match features using FLANN (Fast Library for Approximate Nearest Neighbors) matcher
    So khớp đặc trưng bằng FLANN matcher
    
    FLANN is faster than Brute-Force for large feature sets:
    - Uses approximate nearest neighbor search
    - Much faster for large datasets
    - Slightly less accurate than Brute-Force
    
    FLANN nhanh hơn Brute-Force cho tập đặc trưng lớn:
    - Sử dụng tìm kiếm láng giềng gần nhất xấp xỉ
    - Nhanh hơn nhiều cho dữ liệu lớn
    - Hơi kém chính xác hơn Brute-Force
    
    Args:
        desc1: Descriptors from first image / Descriptors từ ảnh đầu tiên
        desc2: Descriptors from second image / Descriptors từ ảnh thứ hai
        detector_type: Type of detector ('SIFT' or 'ORB') / Loại detector
    
    Returns:
        Matches / Các cặp khớp
    """
    if detector_type == 'SIFT':
        FLANN_INDEX_KDTREE = 1
        index_params = dict(algorithm=FLANN_INDEX_KDTREE, trees=5)
        search_params = dict(checks=50)
        flann = cv2.FlannBasedMatcher(index_params, search_params)
    else:  # ORB
        FLANN_INDEX_LSH = 6
        index_params = dict(algorithm=FLANN_INDEX_LSH,
                           table_number=6,
                           key_size=12,
                           multi_probe_level=1)
        search_params = dict(checks=50)
        flann = cv2.FlannBasedMatcher(index_params, search_params)
    
    matches = flann.knnMatch(desc1, desc2, k=2)
    
    # Apply Lowe's ratio test
    good_matches = []
    for match_pair in matches:
        if len(match_pair) == 2:
            m, n = match_pair
            if m.distance < 0.75 * n.distance:
                good_matches.append(m)
    
    return good_matches

def estimate_homography(kp1, kp2, matches):
    """
    Estimate homography matrix using RANSAC
    Ước tính ma trận homography bằng RANSAC
    
    Homography is a 3x3 transformation matrix that relates corresponding points
    between two images of the same planar surface or taken from the same viewpoint.
    It can be used to warp one image to align with another.
    
    The homography matrix H satisfies: x' = H * x
    where x and x' are corresponding points in homogeneous coordinates.
    
    RANSAC (Random Sample Consensus) is used to:
    - Robustly estimate homography in presence of outliers
    - Randomly sample minimum points (4 for homography) to estimate model
    - Count inliers (points that fit the model within threshold)
    - Return best model with most inliers
    
    Homography là ma trận biến đổi 3x3 liên hệ các điểm tương ứng
    giữa hai ảnh của cùng bề mặt phẳng hoặc chụp từ cùng góc nhìn.
    Nó có thể dùng để biến dạng một ảnh để căn chỉnh với ảnh khác.
    
    Ma trận homography H thỏa mãn: x' = H * x
    trong đó x và x' là các điểm tương ứng trong tọa độ đồng nhất.
    
    RANSAC được sử dụng để:
    - Ước tính homography mạnh mẽ khi có outliers
    - Lấy mẫu ngẫu nhiên số điểm tối thiểu (4 cho homography) để ước tính mô hình
    - Đếm inliers (điểm phù hợp với mô hình trong ngưỡng)
    - Trả về mô hình tốt nhất với nhiều inliers nhất
    
    Args:
        kp1: Keypoints from first image / Keypoints từ ảnh đầu tiên
        kp2: Keypoints from second image / Keypoints từ ảnh thứ hai
        matches: Feature matches / Các cặp khớp đặc trưng
    
    Returns:
        Homography matrix, mask of inliers / Ma trận homography, mask của inliers
    """
    if len(matches) < 4:
        return None, None
    
    # Extract matched points
    src_pts = np.float32([kp1[m.queryIdx].pt for m in matches]).reshape(-1, 1, 2)
    dst_pts = np.float32([kp2[m.trainIdx].pt for m in matches]).reshape(-1, 1, 2)
    
    # Estimate homography using RANSAC
    H, mask = cv2.findHomography(src_pts, dst_pts,
                                 cv2.RANSAC,
                                 ransacReprojThreshold=5.0,
                                 maxIters=2000,
                                 confidence=0.995)
    
    return H, mask

def warp_image(image, H, output_shape):
    """
    Warp image using homography matrix
    Biến dạng ảnh bằng ma trận homography
    
    Args:
        image: Input image / Ảnh đầu vào
        H: Homography matrix / Ma trận homography
        output_shape: Output image shape / Kích thước ảnh đầu ra
    
    Returns:
        Warped image / Ảnh đã biến dạng
    """
    # Ensure H is float32
    if H.dtype != np.float32:
        H = H.astype(np.float32)
    
    warped = cv2.warpPerspective(image, H, output_shape,
                                 flags=cv2.INTER_LINEAR,
                                 borderMode=cv2.BORDER_CONSTANT,
                                 borderValue=(0, 0, 0))
    return warped

def simple_alpha_blend(img1, img2, overlap_region):
    """
    Simple alpha blending for overlapping regions
    Pha trộn alpha đơn giản cho vùng chồng lấp
    
    Args:
        img1: First image / Ảnh đầu tiên
        img2: Second image / Ảnh thứ hai
        overlap_region: Region where images overlap / Vùng ảnh chồng lấp
    
    Returns:
        Blended image / Ảnh đã pha trộn
    """
    result = img1.copy()
    
    # Create mask for overlap region
    mask = np.logical_and(img1.sum(axis=2) > 0, img2.sum(axis=2) > 0)
    
    # Alpha blend in overlap region
    alpha = 0.5
    result[mask] = (alpha * img1[mask] + (1 - alpha) * img2[mask]).astype(np.uint8)
    
    # Copy non-overlapping regions
    result[img1.sum(axis=2) == 0] = img2[img1.sum(axis=2) == 0]
    
    return result

def create_panorama(images, detector_type='SIFT', matcher_type='BF'):
    """
    Create panorama from list of images
    Tạo panorama từ danh sách ảnh
    
    Args:
        images: List of images / Danh sách ảnh
        detector_type: 'SIFT' or 'ORB' / Loại detector
        matcher_type: 'BF' or 'FLANN' / Loại matcher
    
    Returns:
        Panorama image, number of inliers / Ảnh panorama, số inliers
    """
    print(f"  Creating panorama with {detector_type} + {matcher_type}...")
    
    # Start with first image
    panorama = images[0].copy()
    total_inliers = 0
    
    # Stitch remaining images
    for i in range(1, len(images)):
        img1 = panorama
        img2 = images[i]
        
        # Detect features
        if detector_type == 'SIFT':
            kp1, desc1 = detect_features_sift(img1)
            kp2, desc2 = detect_features_sift(img2)
        else:  # ORB
            kp1, desc1 = detect_features_orb(img1)
            kp2, desc2 = detect_features_orb(img2)
        
        if desc1 is None or desc2 is None or len(desc1) < 4 or len(desc2) < 4:
            print(f"    Warning: Not enough features between image {i} and {i+1}")
            continue
        
        # Match features
        if matcher_type == 'BF':
            matches = match_features_bf(desc1, desc2, detector_type)
        else:  # FLANN
            matches = match_features_flann(desc1, desc2, detector_type)
        
        if len(matches) < 4:
            print(f"    Warning: Not enough matches between image {i} and {i+1}")
            continue
        
        # Estimate homography from img2 to img1 (panorama)
        # We want to warp img2 to align with img1
        H, mask = estimate_homography(kp2, kp1, matches)  # Reverse order
        
        if H is None:
            print(f"    Warning: Could not estimate homography between image {i} and {i+1}")
            continue
        
        # Count inliers
        inliers = np.sum(mask) if mask is not None else 0
        total_inliers += inliers
        print(f"    Image {i+1}: {len(matches)} matches, {inliers} inliers")
        
        # Calculate output size
        h1, w1 = img1.shape[:2]
        h2, w2 = img2.shape[:2]
        
        # Get corners of second image (in its coordinate system)
        corners_img2 = np.float32([[0, 0], [w2, 0], [w2, h2], [0, h2]]).reshape(-1, 1, 2)
        # Transform corners to panorama coordinate system
        warped_corners = cv2.perspectiveTransform(corners_img2, H)
        
        # Calculate output dimensions
        corners_img1 = np.float32([[0, 0], [w1, 0], [w1, h1], [0, h1]])
        all_corners = np.concatenate([
            corners_img1,
            warped_corners.reshape(-1, 2)
        ], axis=0)
        
        [x_min, y_min] = np.int32(all_corners.min(axis=0).ravel() - 0.5)
        [x_max, y_max] = np.int32(all_corners.max(axis=0).ravel() + 0.5)
        
        # Translation to make all coordinates positive
        translation_dist = [-x_min, -y_min]
        H_translation = np.array([[1, 0, translation_dist[0]],
                                 [0, 1, translation_dist[1]],
                                 [0, 0, 1]], dtype=np.float32)
        
        # Adjust homography for translation
        H_adjusted = H_translation @ H
        H_adjusted = H_adjusted.astype(np.float32)
        
        # Calculate output dimensions
        output_width = x_max - x_min
        output_height = y_max - y_min
        
        # Warp second image to panorama coordinate system
        warped_img2 = warp_image(img2, H_adjusted, (output_width, output_height))
        
        # Warp first image (panorama) with translation only
        warped_img1 = warp_image(img1, H_translation, (output_width, output_height))
        
        # Blend images
        panorama = simple_alpha_blend(warped_img1, warped_img2, None)
    
    return panorama, total_inliers

def visualize_matches(img1, kp1, img2, kp2, matches, title, save_path):
    """
    Visualize matched keypoints between two images
    Hiển thị keypoints đã khớp giữa hai ảnh
    
    Args:
        img1: First image / Ảnh đầu tiên
        kp1: Keypoints from first image / Keypoints từ ảnh đầu tiên
        img2: Second image / Ảnh thứ hai
        kp2: Keypoints from second image / Keypoints từ ảnh thứ hai
        matches: Feature matches / Các cặp khớp đặc trưng
        title: Plot title / Tiêu đề biểu đồ
        save_path: Path to save figure / Đường dẫn lưu hình
    """
    img_matches = cv2.drawMatches(img1, kp1, img2, kp2, matches[:50], None,
                                  flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
    
    plt.figure(figsize=(15, 10))
    plt.imshow(cv2.cvtColor(img_matches, cv2.COLOR_BGR2RGB))
    plt.title(title, fontsize=14, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def main():
    """
    Main function to run panorama stitching
    Hàm chính để chạy ghép panorama
    """
    # Create results directory
    os.makedirs('results', exist_ok=True)
    
    # Load or create images
    print("Loading images for panorama stitching...")
    image_paths = create_synthetic_panorama_images()
    
    images = []
    for path in image_paths:
        img = cv2.imread(path)
        if img is not None:
            images.append(img)
            print(f"Loaded: {path} - Shape: {img.shape}")
    
    if len(images) < 2:
        print("Error: Need at least 2 images for panorama")
        return
    
    print(f"\nLoaded {len(images)} images")
    
    # Save input images
    print("\nSaving input images...")
    for i, img in enumerate(images):
        cv2.imwrite(f'results/input_image_{i+1}.png', img)
        print(f"Saved: results/input_image_{i+1}.png")
    
    # Create panoramas with different methods
    print("\n" + "="*80)
    print("CREATING PANORAMAS / TAO PANORAMA")
    print("="*80)
    
    results = {}
    
    # SIFT + Brute-Force
    print("\n1. SIFT + Brute-Force Matcher")
    panorama_sift_bf, inliers_sift_bf = create_panorama(images, 'SIFT', 'BF')
    results['SIFT_BF'] = {
        'panorama': panorama_sift_bf,
        'inliers': inliers_sift_bf
    }
    cv2.imwrite('results/panorama_sift_bf.png', panorama_sift_bf)
    print(f"Saved: results/panorama_sift_bf.png")
    
    # SIFT + FLANN
    print("\n2. SIFT + FLANN Matcher")
    panorama_sift_flann, inliers_sift_flann = create_panorama(images, 'SIFT', 'FLANN')
    results['SIFT_FLANN'] = {
        'panorama': panorama_sift_flann,
        'inliers': inliers_sift_flann
    }
    cv2.imwrite('results/panorama_sift_flann.png', panorama_sift_flann)
    print(f"Saved: results/panorama_sift_flann.png")
    
    # ORB + Brute-Force
    print("\n3. ORB + Brute-Force Matcher")
    panorama_orb_bf, inliers_orb_bf = create_panorama(images, 'ORB', 'BF')
    results['ORB_BF'] = {
        'panorama': panorama_orb_bf,
        'inliers': inliers_orb_bf
    }
    cv2.imwrite('results/panorama_orb_bf.png', panorama_orb_bf)
    print(f"Saved: results/panorama_orb_bf.png")
    
    # ORB + FLANN
    print("\n4. ORB + FLANN Matcher")
    panorama_orb_flann, inliers_orb_flann = create_panorama(images, 'ORB', 'FLANN')
    results['ORB_FLANN'] = {
        'panorama': panorama_orb_flann,
        'inliers': inliers_orb_flann
    }
    cv2.imwrite('results/panorama_orb_flann.png', panorama_orb_flann)
    print(f"Saved: results/panorama_orb_flann.png")
    
    # Visualize matches for first two images (SIFT vs ORB)
    print("\nVisualizing feature matches...")
    img1 = images[0]
    img2 = images[1]
    
    # SIFT matches
    kp1_sift, desc1_sift = detect_features_sift(img1)
    kp2_sift, desc2_sift = detect_features_sift(img2)
    if desc1_sift is not None and desc2_sift is not None:
        matches_sift = match_features_bf(desc1_sift, desc2_sift, 'SIFT')
        visualize_matches(img1, kp1_sift, img2, kp2_sift, matches_sift,
                          'SIFT Feature Matches', 'results/matches_sift.png')
    
    # ORB matches
    kp1_orb, desc1_orb = detect_features_orb(img1)
    kp2_orb, desc2_orb = detect_features_orb(img2)
    if desc1_orb is not None and desc2_orb is not None:
        matches_orb = match_features_bf(desc1_orb, desc2_orb, 'ORB')
        visualize_matches(img1, kp1_orb, img2, kp2_orb, matches_orb,
                          'ORB Feature Matches', 'results/matches_orb.png')
    
    # Create comparison visualization
    print("\nCreating comparison visualization...")
    fig, axes = plt.subplots(2, 2, figsize=(20, 16))
    
    axes[0, 0].imshow(cv2.cvtColor(panorama_sift_bf, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title(f'SIFT + BF\nInliers: {inliers_sift_bf}', fontsize=12, fontweight='bold')
    axes[0, 0].axis('off')
    
    axes[0, 1].imshow(cv2.cvtColor(panorama_sift_flann, cv2.COLOR_BGR2RGB))
    axes[0, 1].set_title(f'SIFT + FLANN\nInliers: {inliers_sift_flann}', fontsize=12, fontweight='bold')
    axes[0, 1].axis('off')
    
    axes[1, 0].imshow(cv2.cvtColor(panorama_orb_bf, cv2.COLOR_BGR2RGB))
    axes[1, 0].set_title(f'ORB + BF\nInliers: {inliers_orb_bf}', fontsize=12, fontweight='bold')
    axes[1, 0].axis('off')
    
    axes[1, 1].imshow(cv2.cvtColor(panorama_orb_flann, cv2.COLOR_BGR2RGB))
    axes[1, 1].set_title(f'ORB + FLANN\nInliers: {inliers_orb_flann}', fontsize=12, fontweight='bold')
    axes[1, 1].axis('off')
    
    plt.suptitle('Panorama Comparison / So sanh Panorama', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('results/panorama_comparison.png', dpi=300, bbox_inches='tight')
    print("Saved: results/panorama_comparison.png")
    plt.close()
    
    # Print comparison table
    print("\n" + "="*80)
    print("FEATURE DETECTOR COMPARISON / SO SANH BO PHAT HIEN DAC TRUNG")
    print("="*80)
    print(f"{'Method / Phuong phap':<30} {'Inliers':<20} {'Panorama Size':<20}")
    print("-"*80)
    print(f"{'SIFT + BF':<30} {inliers_sift_bf:<20} {panorama_sift_bf.shape[1]}x{panorama_sift_bf.shape[0]}")
    print(f"{'SIFT + FLANN':<30} {inliers_sift_flann:<20} {panorama_sift_flann.shape[1]}x{panorama_sift_flann.shape[0]}")
    print(f"{'ORB + BF':<30} {inliers_orb_bf:<20} {panorama_orb_bf.shape[1]}x{panorama_orb_bf.shape[0]}")
    print(f"{'ORB + FLANN':<30} {inliers_orb_flann:<20} {panorama_orb_flann.shape[1]}x{panorama_orb_flann.shape[0]}")
    print("="*80)
    
    # Create detailed comparison report
    markdown_content = """# Panorama Stitching Results
# Kết quả ghép panorama

## Feature Detector Comparison / So sánh bộ phát hiện đặc trưng

### Statistics / Thống kê

| Method / Phương pháp | Inliers | Panorama Size |
|---------------------|---------|---------------|
| SIFT + BF | {} | {}x{} |
| SIFT + FLANN | {} | {}x{} |
| ORB + BF | {} | {}x{} |
| ORB + FLANN | {} | {}x{} |

## Analysis / Phân tích

### SIFT (Scale-Invariant Feature Transform)

#### Strengths / Ưu điểm:
- **High accuracy** / Độ chính xác cao: Robust feature detection across scale and rotation
- **Scale invariance** / Bất biến tỷ lệ: Works well with images at different scales
- **Rotation invariance** / Bất biến xoay: Handles rotated images effectively
- **Rich descriptors** / Descriptors phong phú: 128-dimensional descriptors provide detailed information
- **Good for complex scenes** / Tốt cho cảnh phức tạp: Performs well in textured and complex environments
- **More inliers** / Nhiều inliers hơn: Typically produces more reliable matches

#### Weaknesses / Nhược điểm:
- **Computationally expensive** / Tốn tính toán: Slower than ORB, especially for large images
- **Not real-time** / Không thời gian thực: Too slow for real-time applications
- **Patented algorithm** / Thuật toán có bản quyền: May have licensing restrictions (though open in OpenCV)
- **Memory intensive** / Tốn bộ nhớ: Requires more memory for descriptors

### ORB (Oriented FAST and Rotated BRIEF)

#### Strengths / Ưu điểm:
- **Fast computation** / Tính toán nhanh: Much faster than SIFT, suitable for real-time
- **Free and open** / Miễn phí và mở: No licensing restrictions
- **Rotation invariant** / Bất biến xoay: Handles rotation changes
- **Low memory usage** / Sử dụng bộ nhớ thấp: Binary descriptors are compact
- **Good for mobile devices** / Tốt cho thiết bị di động: Efficient for resource-constrained devices
- **Real-time capable** / Có khả năng thời gian thực: Fast enough for video processing

#### Weaknesses / Nhược điểm:
- **Less robust** / Ít mạnh mẽ hơn: More sensitive to scale and illumination changes
- **Fewer inliers** / Ít inliers hơn: Typically produces fewer reliable matches
- **Less accurate** / Kém chính xác hơn: May fail in challenging conditions
- **Binary descriptors** / Descriptors nhị phân: Less descriptive than SIFT's floating-point descriptors
- **Sensitive to noise** / Nhạy cảm với nhiễu: Performance degrades with image noise

## Matcher Comparison / So sánh Matcher

### Brute-Force (BF) Matcher
- **Exact matching** / So khớp chính xác: Compares all descriptors
- **Simple implementation** / Triển khai đơn giản: Straightforward algorithm
- **Good for small datasets** / Tốt cho dữ liệu nhỏ: Efficient when feature count is low
- **Slower for large sets** / Chậm hơn cho tập lớn: O(n*m) complexity

### FLANN Matcher
- **Approximate matching** / So khớp xấp xỉ: Uses approximate nearest neighbor search
- **Faster for large datasets** / Nhanh hơn cho dữ liệu lớn: More efficient with many features
- **Good for real-time** / Tốt cho thời gian thực: Suitable for video processing
- **Slightly less accurate** / Hơi kém chính xác: Trade-off between speed and accuracy

## Qualitative Comparison / So sánh định tính

### Visual Quality / Chất lượng trực quan

1. **Seam quality** / Chất lượng đường nối:
   - SIFT typically produces smoother seams with fewer artifacts
   - SIFT thường tạo đường nối mịn hơn với ít artifacts hơn
   - ORB may show more visible seams and misalignments
   - ORB có thể hiển thị nhiều đường nối và lệch hơn

2. **Alignment accuracy** / Độ chính xác căn chỉnh:
   - SIFT provides better alignment, especially in challenging conditions
   - SIFT cung cấp căn chỉnh tốt hơn, đặc biệt trong điều kiện khó
   - ORB may struggle with large scale differences or poor lighting
   - ORB có thể gặp khó khăn với sự khác biệt tỷ lệ lớn hoặc ánh sáng kém

3. **Robustness** / Tính mạnh mẽ:
   - SIFT handles various transformations better (scale, rotation, illumination)
   - SIFT xử lý các biến đổi khác nhau tốt hơn (tỷ lệ, xoay, ánh sáng)
   - ORB is more sensitive to these changes
   - ORB nhạy cảm hơn với những thay đổi này

## Quantitative Comparison / So sánh định lượng

Based on the computed statistics:
- **Number of inliers**: Higher is better, indicates more reliable matches
- **Panorama size**: Should be consistent across methods for same input

Dựa trên thống kê đã tính:
- **Số inliers**: Cao hơn tốt hơn, cho thấy nhiều cặp khớp đáng tin cậy hơn
- **Kích thước panorama**: Nên nhất quán giữa các phương pháp cho cùng đầu vào

## Conclusion / Kết luận

For most applications:
- **SIFT is preferred** when accuracy and robustness are critical
- **SIFT được ưa chuộng** khi độ chính xác và tính mạnh mẽ là quan trọng
- **ORB is suitable** for real-time applications or when speed is essential
- **ORB phù hợp** cho ứng dụng thời gian thực hoặc khi tốc độ là cần thiết

The choice depends on the specific requirements:
- High quality panoramas → SIFT
- Real-time processing → ORB
- Balanced approach → SIFT with FLANN matcher for speed

Lựa chọn phụ thuộc vào yêu cầu cụ thể:
- Panorama chất lượng cao → SIFT
- Xử lý thời gian thực → ORB
- Cách tiếp cận cân bằng → SIFT với FLANN matcher để tăng tốc

## Images / Hình ảnh

### Feature Matches / Các cặp khớp đặc trưng
![SIFT Matches](matches_sift.png)
![ORB Matches](matches_orb.png)

### Panorama Comparison / So sánh Panorama
![Panorama Comparison](panorama_comparison.png)

*Note: Insert additional images here / Chèn thêm hình ảnh ở đây*
""".format(
        inliers_sift_bf, panorama_sift_bf.shape[1], panorama_sift_bf.shape[0],
        inliers_sift_flann, panorama_sift_flann.shape[1], panorama_sift_flann.shape[0],
        inliers_orb_bf, panorama_orb_bf.shape[1], panorama_orb_bf.shape[0],
        inliers_orb_flann, panorama_orb_flann.shape[1], panorama_orb_flann.shape[0]
    )
    
    with open('results/panorama_stitching_results.md', 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print("\nDetailed results saved to: results/panorama_stitching_results.md")
    try:
        print("\nProcessing complete! / Xu ly hoan tat!")
    except:
        print("\nProcessing complete!")

if __name__ == "__main__":
    main()

