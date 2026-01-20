"""
Face Preprocessing Utilities
"""
import numpy as np
from PIL import Image
import cv2

def preprocess_face(face_image: np.ndarray, target_size: tuple = (160, 160)) -> np.ndarray:
    """
    Preprocess face image for model input
    
    Args:
        face_image: Face image as numpy array (RGB)
        target_size: Target size (width, height)
        
    Returns:
        Preprocessed face image
    """
    # Convert to PIL Image for resizing
    if isinstance(face_image, np.ndarray):
        pil_image = Image.fromarray(face_image)
    else:
        pil_image = face_image
    
    # Resize to target size
    pil_image = pil_image.resize(target_size, Image.LANCZOS)
    
    # Convert back to numpy array
    face_array = np.array(pil_image)
    
    # Normalize pixel values to [0, 1]
    face_array = face_array.astype('float32') / 255.0
    
    return face_array

def align_face(face_image: np.ndarray, landmarks: dict = None) -> np.ndarray:
    """
    Align face using facial landmarks (optional enhancement)
    
    Args:
        face_image: Face image
        landmarks: Facial landmarks dictionary
        
    Returns:
        Aligned face image
    """
    # Basic implementation - can be enhanced with landmark-based alignment
    return face_image

