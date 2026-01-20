"""
FastAPI Backend for Face Recognition using FaceNet and VGGFace
"""
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import numpy as np
import cv2
from PIL import Image
import io
from typing import List, Optional
import base64

from models.facenet_model import FaceNetModel
from models.vggface_model import VGGFaceModel
from utils.face_detection import detect_faces
from utils.face_utils import preprocess_face

app = FastAPI(title="Face Recognition API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize models
facenet_model = None
vggface_model = None

@app.on_event("startup")
async def load_models():
    """Load models on startup"""
    global facenet_model, vggface_model
    try:
        facenet_model = FaceNetModel()
        print("FaceNet model loaded successfully")
    except Exception as e:
        print(f"Warning: Could not load FaceNet model: {e}")
    
    try:
        vggface_model = VGGFaceModel()
        print("VGGFace model loaded successfully")
    except Exception as e:
        print(f"Warning: Could not load VGGFace model: {e}")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Face Recognition API",
        "status": "running",
        "models": {
            "facenet": facenet_model is not None,
            "vggface": vggface_model is not None
        }
    }

@app.post("/detect-faces")
async def detect_faces_endpoint(file: UploadFile = File(...)):
    """Detect faces in uploaded image"""
    try:
        # Read image
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if img is None:
            raise HTTPException(status_code=400, detail="Invalid image format")
        
        # Detect faces
        faces = detect_faces(img)
        
        return {
            "num_faces": len(faces),
            "faces": [{"x": int(f[0]), "y": int(f[1]), "w": int(f[2]), "h": int(f[3])} for f in faces]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/extract-embeddings")
async def extract_embeddings(
    file: UploadFile = File(...),
    model: str = "facenet"
):
    """Extract face embeddings using specified model"""
    try:
        if model == "facenet" and facenet_model is None:
            raise HTTPException(status_code=503, detail="FaceNet model not loaded")
        if model == "vggface" and vggface_model is None:
            raise HTTPException(status_code=503, detail="VGGFace model not loaded")
        
        # Read image
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if img is None:
            raise HTTPException(status_code=400, detail="Invalid image format")
        
        # Convert BGR to RGB
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Detect and extract faces
        faces = detect_faces(img)
        
        if len(faces) == 0:
            return {"num_faces": 0, "embeddings": []}
        
        embeddings = []
        for face in faces:
            x, y, w, h = face
            face_img = img_rgb[y:y+h, x:x+w]
            
            # Extract embedding
            if model == "facenet":
                embedding = facenet_model.get_embedding(face_img)
            else:
                embedding = vggface_model.get_embedding(face_img)
            
            embeddings.append({
                "bbox": {"x": int(x), "y": int(y), "w": int(w), "h": int(h)},
                "embedding": embedding.tolist()
            })
        
        return {
            "num_faces": len(embeddings),
            "model": model,
            "embeddings": embeddings
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/compare-faces")
async def compare_faces(
    file1: UploadFile = File(...),
    file2: UploadFile = File(...),
    model: str = "facenet"
):
    """Compare two faces and return similarity score"""
    try:
        if model == "facenet" and facenet_model is None:
            raise HTTPException(status_code=503, detail="FaceNet model not loaded")
        if model == "vggface" and vggface_model is None:
            raise HTTPException(status_code=503, detail="VGGFace model not loaded")
        
        # Read images
        contents1 = await file1.read()
        contents2 = await file2.read()
        
        img1 = cv2.imdecode(np.frombuffer(contents1, np.uint8), cv2.IMREAD_COLOR)
        img2 = cv2.imdecode(np.frombuffer(contents2, np.uint8), cv2.IMREAD_COLOR)
        
        if img1 is None or img2 is None:
            raise HTTPException(status_code=400, detail="Invalid image format")
        
        img1_rgb = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)
        img2_rgb = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
        
        # Detect faces
        faces1 = detect_faces(img1)
        faces2 = detect_faces(img2)
        
        if len(faces1) == 0 or len(faces2) == 0:
            raise HTTPException(status_code=400, detail="No faces detected in one or both images")
        
        # Use first face from each image
        x1, y1, w1, h1 = faces1[0]
        x2, y2, w2, h2 = faces2[0]
        
        face1_img = img1_rgb[y1:y1+h1, x1:x1+w1]
        face2_img = img2_rgb[y2:y2+h2, x2:x2+w2]
        
        # Extract embeddings
        if model == "facenet":
            emb1 = facenet_model.get_embedding(face1_img)
            emb2 = facenet_model.get_embedding(face2_img)
        else:
            emb1 = vggface_model.get_embedding(face1_img)
            emb2 = vggface_model.get_embedding(face2_img)
        
        # Calculate cosine similarity
        similarity = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
        
        # Convert numpy types to native Python types for JSON serialization
        similarity_float = float(similarity)
        is_match = bool(similarity_float > 0.6)  # Threshold for face matching
        
        return {
            "similarity": similarity_float,
            "model": model,
            "is_match": is_match
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

