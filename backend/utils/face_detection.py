"""
Face Detection Utilities using MTCNN
"""
import cv2
import numpy as np
from mtcnn import MTCNN

# Initialize MTCNN detector
detector = MTCNN()

def detect_faces(image: np.ndarray) -> list:
    """
    Detect faces in an image using MTCNN
    
    Args:
        image: Input image (BGR format for OpenCV)
        
    Returns:
        List of bounding boxes [(x, y, width, height), ...]
    """
    # Convert BGR to RGB for MTCNN
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Detect faces
    results = detector.detect_faces(rgb_image)
    
    # Extract bounding boxes
    faces = []
    for result in results:
        x, y, width, height = result['box']
        faces.append((x, y, width, height))
    
    return faces

def draw_faces(image: np.ndarray, faces: list) -> np.ndarray:
    """
    Draw bounding boxes around detected faces
    
    Args:
        image: Input image
        faces: List of bounding boxes
        
    Returns:
        Image with drawn bounding boxes
    """
    img_copy = image.copy()
    for x, y, w, h in faces:
        cv2.rectangle(img_copy, (x, y), (x + w, y + h), (0, 255, 0), 2)
    return img_copy

