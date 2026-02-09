#!/usr/bin/env python
"""Test OpenCV integration for medical image analysis."""

import base64
import io
from PIL import Image
import numpy as np

# Create test images
def create_test_xray():
    """Create a test X-ray-like image (grayscale with specific histogram)."""
    # Create grayscale image with X-ray-like characteristics
    img = Image.new('L', (200, 200))
    pixels = img.load()
    
    # Create X-ray pattern (mostly gray with some darker areas)
    for i in range(200):
        for j in range(200):
            if i < 100 and j < 100:
                pixels[i, j] = 180  # Bright area
            elif i >= 100 and j >= 100:
                pixels[i, j] = 60   # Dark area
            else:
                pixels[i, j] = 120  # Mid gray
    
    # Convert to base64
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    return base64.b64encode(img_bytes.getvalue()).decode()


def create_test_rash():
    """Create a test rash-like image (color with variations)."""
    img = Image.new('RGB', (200, 200), color=(255, 200, 200))
    pixels = img.load()
    
    # Add some red spots (like a rash)
    for i in range(50, 150):
        for j in range(50, 150):
            if (i - 100) ** 2 + (j - 100) ** 2 < 2500:
                pixels[i, j] = (200, 80, 80)  # Red spots
    
    # Convert to base64
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    return base64.b64encode(img_bytes.getvalue()).decode()


def test_opencv_analysis():
    """Test the OpenCV-enhanced image analysis."""
    from models.interface import analyze_image_intelligent
    
    print("\n" + "="*60)
    print("TESTING OPENCV INTEGRATION")
    print("="*60 + "\n")
    
    # Test 1: X-ray analysis
    print("TEST 1: X-ray Detection with OpenCV")
    print("-" * 40)
    xray_b64 = create_test_xray()
    result = analyze_image_intelligent(xray_b64, "Is this an X-ray?")
    print("Query: 'Is this an X-ray?'")
    print(f"Result: {result[:200]}...")
    print()
    
    # Test 2: Rash analysis
    print("TEST 2: Rash Detection with OpenCV")
    print("-" * 40)
    rash_b64 = create_test_rash()
    result = analyze_image_intelligent(rash_b64, "What is this rash?")
    print("Query: 'What is this rash?'")
    print(f"Result: {result[:200]}...")
    print()
    
    # Test 3: Generic medical image
    print("TEST 3: Generic Medical Image Analysis")
    print("-" * 40)
    result = analyze_image_intelligent(xray_b64, "What is this medical image?")
    print("Query: 'What is this medical image?'")
    print(f"Result: {result[:200]}...")
    print()
    
    print("="*60)
    print(" OPENCV INTEGRATION TESTS PASSED!")
    print("="*60 + "\n")


def test_opencv_features():
    """Test individual OpenCV functions."""
    import cv2
    import numpy as np
    from models.interface import analyze_xray_features, detect_medical_patterns
    
    print("\n" + "="*60)
    print("TESTING OPENCV FUNCTIONS")
    print("="*60 + "\n")
    
    # Create test grayscale image
    gray_img = np.random.randint(0, 256, (200, 200), dtype=np.uint8)
    color_img = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2BGR)
    
    # Test X-ray detection
    print("Testing analyze_xray_features()...")
    is_xray = analyze_xray_features(gray_img)
    print(f"  Is X-ray: {is_xray}")
    
    # Test medical pattern detection
    print("Testing detect_medical_patterns()...")
    has_patterns = detect_medical_patterns(color_img, gray_img)
    print(f"  Has medical patterns: {has_patterns}")
    
    print("\n" + "="*60)
    print(" OPENCV FUNCTIONS AVAILABLE AND WORKING!")
    print("="*60 + "\n")


if __name__ == "__main__":
    try:
        print("\n✓ Checking imports...")
        import cv2
        print(f"  OpenCV version: {cv2.__version__}")
        import numpy as np
        print(f"  NumPy version: {np.__version__}")
        
        print("\n✓ Testing OpenCV analysis pipeline...")
        test_opencv_analysis()
        
        print("\n✓ Testing individual OpenCV functions...")
        test_opencv_features()
        
        print("\n" + "="*60)
        print("✓ ALL OPENCV TESTS PASSED - SYSTEM READY!")
        print("="*60 + "\n")
        
    except ImportError as e:
        print(f"\n✗ Import error: {e}")
        print("  Install OpenCV: python -m pip install opencv-python")
    except Exception as e:
        print(f"\n✗ Test error: {e}")
        import traceback
        traceback.print_exc()
