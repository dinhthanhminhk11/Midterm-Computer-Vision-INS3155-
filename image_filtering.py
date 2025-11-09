"""
Image Filtering for Noise Removal and Enhancement
Lọc nhiễu và tăng cường ảnh bằng các bộ lọc truyền thống

This script demonstrates various image filtering techniques:
- Mean filter (3x3 kernel)
- Gaussian filter (sigma=1)
- Median filter (kernel=3)
- Laplacian sharpening

Script này minh họa các kỹ thuật lọc ảnh:
- Bộ lọc trung bình (kernel 3x3)
- Bộ lọc Gaussian (sigma=1)
- Bộ lọc trung vị (kernel=3)
- Làm sắc nét Laplacian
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

def download_lena_image():
    """
    Download Lena image if not exists
    Tải ảnh Lena nếu chưa có
    """
    lena_path = "lungn1062.jpeg"
    if not os.path.exists(lena_path):
        # Use a standard Lena image URL or create a test image
        # Sử dụng URL ảnh Lena chuẩn hoặc tạo ảnh test
        print("Downloading Lena image...")
        try:
            # Try to download from a reliable source
            url = "https://upload.wikimedia.org/wikipedia/en/7/7d/Lenna_%28test_image%29.png"
            urlretrieve(url, lena_path)
            print(f"Downloaded Lena image to {lena_path}")
        except:
            # If download fails, create a synthetic test image
            print("Download failed. Creating synthetic test image...")
            # Create a synthetic image with patterns
            img = np.zeros((512, 512), dtype=np.uint8)
            # Add some patterns
            for i in range(0, 512, 64):
                img[i:i+32, :] = 255
                img[:, i:i+32] = 255
            # Add circular pattern
            y, x = np.ogrid[:512, :512]
            mask = (x - 256)**2 + (y - 256)**2 <= 100**2
            img[mask] = 128
            cv2.imwrite(lena_path, img)
            print(f"Created synthetic test image at {lena_path}")
    return lena_path

def add_gaussian_noise(image, mean=0, std=25):
    """
    Add Gaussian noise to image
    Thêm nhiễu Gaussian vào ảnh
    
    Args:
        image: Input grayscale image / Ảnh xám đầu vào
        mean: Mean of noise / Giá trị trung bình của nhiễu
        std: Standard deviation of noise / Độ lệch chuẩn của nhiễu
    
    Returns:
        Noisy image / Ảnh có nhiễu
    """
    noise = np.random.normal(mean, std, image.shape)
    noisy = np.clip(image.astype(np.float32) + noise, 0, 255).astype(np.uint8)
    return noisy

def mean_filter(image, kernel_size=3):
    """
    Apply mean filter (box filter)
    Áp dụng bộ lọc trung bình (box filter)
    
    Args:
        image: Input image / Ảnh đầu vào
        kernel_size: Size of kernel / Kích thước kernel
    
    Returns:
        Filtered image / Ảnh đã lọc
    """
    return cv2.blur(image, (kernel_size, kernel_size))

def gaussian_filter(image, sigma=1.0, kernel_size=None):
    """
    Apply Gaussian filter
    Áp dụng bộ lọc Gaussian
    
    Args:
        image: Input image / Ảnh đầu vào
        sigma: Standard deviation / Độ lệch chuẩn
        kernel_size: Size of kernel (auto if None) / Kích thước kernel (tự động nếu None)
    
    Returns:
        Filtered image / Ảnh đã lọc
    """
    if kernel_size is None:
        # Calculate kernel size from sigma
        kernel_size = int(6 * sigma + 1)
        if kernel_size % 2 == 0:
            kernel_size += 1
    return cv2.GaussianBlur(image, (kernel_size, kernel_size), sigma)

def median_filter(image, kernel_size=3):
    """
    Apply median filter
    Áp dụng bộ lọc trung vị
    
    Args:
        image: Input image / Ảnh đầu vào
        kernel_size: Size of kernel / Kích thước kernel
    
    Returns:
        Filtered image / Ảnh đã lọc
    """
    return cv2.medianBlur(image, kernel_size)

def laplacian_sharpening(image, alpha=1.0):
    """
    Apply Laplacian sharpening
    Áp dụng làm sắc nét Laplacian
    
    Args:
        image: Input image / Ảnh đầu vào
        alpha: Sharpening strength / Độ mạnh của làm sắc nét
    
    Returns:
        Sharpened image / Ảnh đã làm sắc nét
    """
    # Convert to float for processing
    img_float = image.astype(np.float32)
    
    # Apply Laplacian filter
    laplacian = cv2.Laplacian(image, cv2.CV_32F, ksize=3)
    
    # Sharpening: original - alpha * laplacian
    sharpened = img_float - alpha * laplacian
    
    # Clip to valid range and convert back
    sharpened = np.clip(sharpened, 0, 255).astype(np.uint8)
    return sharpened

def calculate_psnr(img1, img2):
    """
    Calculate PSNR (Peak Signal-to-Noise Ratio) between two images
    Tính PSNR giữa hai ảnh
    
    Args:
        img1: First image (reference) / Ảnh thứ nhất (tham chiếu)
        img2: Second image / Ảnh thứ hai
    
    Returns:
        PSNR value in dB / Giá trị PSNR tính bằng dB
    """
    # Ensure images are float
    img1 = img1.astype(np.float64)
    img2 = img2.astype(np.float64)
    
    # Calculate MSE (Mean Squared Error)
    mse = np.mean((img1 - img2) ** 2)
    
    # Avoid division by zero
    if mse == 0:
        return float('inf')
    
    # Calculate PSNR
    max_pixel = 255.0
    psnr = 20 * np.log10(max_pixel / np.sqrt(mse))
    
    return psnr

def create_comparison_plot(original, noisy, filtered_images, titles, save_path):
    """
    Create side-by-side comparison plot
    Tạo biểu đồ so sánh cạnh nhau
    
    Args:
        original: Original image / Ảnh gốc
        noisy: Noisy image / Ảnh có nhiễu
        filtered_images: List of filtered images / Danh sách ảnh đã lọc
        titles: List of titles / Danh sách tiêu đề
        save_path: Path to save figure / Đường dẫn lưu hình
    """
    num_filters = len(filtered_images)
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle('Image Filtering Comparison / So sánh các bộ lọc ảnh', 
                 fontsize=16, fontweight='bold')
    
    # Original image
    axes[0, 0].imshow(original, cmap='gray')
    axes[0, 0].set_title('Original Image / Ảnh gốc', fontsize=12)
    axes[0, 0].axis('off')
    
    # Noisy image
    axes[0, 1].imshow(noisy, cmap='gray')
    axes[0, 1].set_title('Noisy Image / Ảnh có nhiễu', fontsize=12)
    axes[0, 1].axis('off')
    
    # First filtered image
    axes[0, 2].imshow(filtered_images[0], cmap='gray')
    axes[0, 2].set_title(titles[0], fontsize=12)
    axes[0, 2].axis('off')
    
    # Remaining filtered images
    for i in range(1, min(num_filters, 5)):
        row = 1
        col = i - 1
        axes[row, col].imshow(filtered_images[i], cmap='gray')
        axes[row, col].set_title(titles[i], fontsize=12)
        axes[row, col].axis('off')
    
    # Hide unused subplots
    for i in range(num_filters + 2, 6):
        row = (i - 2) // 3
        col = (i - 2) % 3
        if row < 2 and col < 3:
            axes[row, col].axis('off')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Comparison plot saved to: {save_path}")
    plt.close()

def main():
    """
    Main function to run the image filtering demonstration
    Hàm chính để chạy minh họa lọc ảnh
    """
    # Create results directory
    os.makedirs('results', exist_ok=True)
    
    # Load or download Lena image
    print("Loading image...")
    lena_path = download_lena_image()
    original = cv2.imread(lena_path, cv2.IMREAD_GRAYSCALE)
    
    if original is None:
        print(f"Error: Could not load image from {lena_path}")
        return
    
    print(f"Image loaded: {original.shape}")
    
    # Add Gaussian noise
    print("Adding Gaussian noise...")
    noisy = add_gaussian_noise(original, mean=0, std=25)
    
    # Apply filters
    print("Applying filters...")
    
    # Mean filter (3x3)
    filtered_mean = mean_filter(noisy, kernel_size=3)
    
    # Gaussian filter (sigma=1)
    filtered_gaussian = gaussian_filter(noisy, sigma=1.0)
    
    # Median filter (kernel=3)
    filtered_median = median_filter(noisy, kernel_size=3)
    
    # Laplacian sharpening
    filtered_laplacian = laplacian_sharpening(noisy, alpha=1.0)
    
    # Calculate PSNR for each filtered image compared to original
    print("\nCalculating PSNR...")
    psnr_noisy = calculate_psnr(original, noisy)
    psnr_mean = calculate_psnr(original, filtered_mean)
    psnr_gaussian = calculate_psnr(original, filtered_gaussian)
    psnr_median = calculate_psnr(original, filtered_median)
    psnr_laplacian = calculate_psnr(original, filtered_laplacian)
    
    # Print results table
    print("\n" + "="*70)
    try:
        print("PSNR COMPARISON TABLE / BANG SO SANH PSNR")
    except:
        print("PSNR COMPARISON TABLE")
    print("="*70)
    try:
        print(f"{'Method / Phuong phap':<30} {'PSNR (dB)':<15}")
    except:
        print(f"{'Method':<30} {'PSNR (dB)':<15}")
    print("-"*70)
    try:
        print(f"{'Noisy Image / Anh co nhieu':<30} {psnr_noisy:<15.4f}")
        print(f"{'Mean Filter (3x3)':<30} {psnr_mean:<15.4f}")
        print(f"{'Gaussian Filter (sigma=1)':<30} {psnr_gaussian:<15.4f}")
        print(f"{'Median Filter (3x3)':<30} {psnr_median:<15.4f}")
        print(f"{'Laplacian Sharpening':<30} {psnr_laplacian:<15.4f}")
    except:
        print(f"{'Noisy Image':<30} {psnr_noisy:<15.4f}")
        print(f"{'Mean Filter (3x3)':<30} {psnr_mean:<15.4f}")
        print(f"{'Gaussian Filter (sigma=1)':<30} {psnr_gaussian:<15.4f}")
        print(f"{'Median Filter (3x3)':<30} {psnr_median:<15.4f}")
        print(f"{'Laplacian Sharpening':<30} {psnr_laplacian:<15.4f}")
    print("="*70)
    
    # Save individual images
    print("\nSaving individual images...")
    cv2.imwrite('results/original.png', original)
    print("Saved: results/original.png")
    
    cv2.imwrite('results/noisy.png', noisy)
    print("Saved: results/noisy.png")
    
    cv2.imwrite('results/filtered_mean_3x3.png', filtered_mean)
    print("Saved: results/filtered_mean_3x3.png")
    
    cv2.imwrite('results/filtered_gaussian_sigma1.png', filtered_gaussian)
    print("Saved: results/filtered_gaussian_sigma1.png")
    
    cv2.imwrite('results/filtered_median_3x3.png', filtered_median)
    print("Saved: results/filtered_median_3x3.png")
    
    cv2.imwrite('results/filtered_laplacian_sharpening.png', filtered_laplacian)
    print("Saved: results/filtered_laplacian_sharpening.png")
    
    # Create comparison plot
    filtered_images = [filtered_mean, filtered_gaussian, filtered_median, filtered_laplacian]
    titles = [
        f'Mean Filter (3x3)\nPSNR: {psnr_mean:.2f} dB',
        f'Gaussian Filter (σ=1)\nPSNR: {psnr_gaussian:.2f} dB',
        f'Median Filter (3x3)\nPSNR: {psnr_median:.2f} dB',
        f'Laplacian Sharpening\nPSNR: {psnr_laplacian:.2f} dB'
    ]
    
    create_comparison_plot(original, noisy, filtered_images, titles, 
                          'results/filtering_comparison.png')
    
    # Save comparison table to Markdown
    markdown_content = """# Image Filtering Comparison Results
# Kết quả so sánh các bộ lọc ảnh

## PSNR Comparison Table / Bảng so sánh PSNR

| Method / Phương pháp | PSNR (dB) |
|---------------------|-----------|
| Noisy Image / Ảnh có nhiễu | {:.4f} |
| Mean Filter (3x3) | {:.4f} |
| Gaussian Filter (σ=1) | {:.4f} |
| Median Filter (3x3) | {:.4f} |
| Laplacian Sharpening | {:.4f} |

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
""".format(psnr_noisy, psnr_mean, psnr_gaussian, psnr_median, psnr_laplacian)
    
    with open('results/comparison_results.md', 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print("\nComparison results saved to: results/comparison_results.md")
    try:
        print("\nProcessing complete! / Xu ly hoan tat!")
    except:
        print("\nProcessing complete!")

if __name__ == "__main__":
    main()

