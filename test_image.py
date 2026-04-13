import cv2
import matplotlib.pyplot as plt

# 👉 CHANGE THIS NAME IF NEEDED
image_path = "data/train/NORMAL/IM-0115-0001.jpeg"

# Read image
img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

# Check if image loaded
if img is None:
    print("❌ Error: Image not found. Check file path.")
else:
    print("✅ Image loaded successfully")

    # Show image
    plt.imshow(img, cmap='gray')
    plt.title("Test X-ray Image")
    plt.axis('off')
    plt.show()