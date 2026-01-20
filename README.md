# Face Recognition App

A complete face recognition application using CNN models (FaceNet and VGGFace) with both backend and frontend built in Python.

## Features

- **Face Detection**: Detect faces in images using MTCNN
- **Face Embeddings**: Extract face embeddings using FaceNet or VGGFace models
- **Face Comparison**: Compare two faces and calculate similarity scores
- **Modern UI**: Beautiful Streamlit-based frontend
- **RESTful API**: FastAPI backend for easy integration

## Architecture

- **Backend**: FastAPI (Python)
- **Frontend**: Streamlit (Python)
- **Models**: FaceNet, VGGFace
- **Face Detection**: MTCNN

## Project Structure

```
model-facenet-vggface/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── models/
│   │   ├── facenet_model.py    # FaceNet model implementation
│   │   └── vggface_model.py    # VGGFace model implementation
│   └── utils/
│       ├── face_detection.py   # MTCNN face detection
│       └── face_utils.py       # Face preprocessing utilities
├── frontend/
│   └── app.py                  # Streamlit frontend
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Installation

1. **Clone or navigate to the project directory**

2. **Create a virtual environment** (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Upgrade pip and install build tools** (important for Python 3.14+):
```bash
pip install --upgrade pip setuptools wheel
```

4. **Install dependencies**:
```bash
pip install -r requirements.txt
```

**⚠️ Important**: TensorFlow and many ML libraries do **not** support Python 3.14 yet. 

**Recommended**: Use Python 3.11 or 3.12 for best compatibility:

```bash
# Install Python 3.11 via Homebrew (if not installed)
brew install python@3.11

# Create venv with Python 3.11
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

If you must use Python 3.14, try the alternative requirements file (may have limited functionality):
```bash
pip install -r requirements-py314.txt
```

## Usage

### Starting the Backend

1. Navigate to the backend directory:
```bash
cd backend
```

2. Start the FastAPI server:
```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### Starting the Frontend

1. In a new terminal, navigate to the frontend directory:
```bash
cd frontend
```

2. Start the Streamlit app:
```bash
streamlit run app.py
```

The frontend will open in your browser at `http://localhost:8501`

## API Endpoints

### Health Check
- **GET** `/` - Check API status and model availability

### Face Detection
- **POST** `/detect-faces` - Detect faces in an uploaded image
  - Returns: Number of faces and bounding boxes

### Extract Embeddings
- **POST** `/extract-embeddings` - Extract face embeddings
  - Parameters:
    - `file`: Image file
    - `model`: "facenet" or "vggface"
  - Returns: Face embeddings for each detected face

### Compare Faces
- **POST** `/compare-faces` - Compare two faces
  - Parameters:
    - `file1`: First image file
    - `file2`: Second image file
    - `model`: "facenet" or "vggface"
  - Returns: Similarity score and match status

## Frontend Features

1. **Face Detection Tab**: Upload an image to detect and visualize faces
2. **Extract Embeddings Tab**: Extract and analyze face embeddings
3. **Compare Faces Tab**: Compare two faces and get similarity scores

## Model Information

### FaceNet
- Input size: 160x160 pixels
- Embedding dimension: 128 (with pre-trained model)
- Uses triplet loss for training

### VGGFace
- Input size: 224x224 pixels
- Available variants: VGG16, ResNet50, SENet50
- Embedding dimension: 512 (with pre-trained model)

## Notes

### Model Compatibility

- **FaceNet**: Uses a placeholder model by default. For production, download pre-trained FaceNet weights from official sources.
- **VGGFace**: 
  - The `keras-vggface` package is not fully compatible with Keras 3.x (used by TensorFlow 2.15+)
  - The app will automatically use a placeholder VGGFace model
  - For full VGGFace support, you would need to use Keras 2.x (TensorFlow 2.13 or earlier)
  - The placeholder model will still work for demonstration purposes

### Production Use

For production use:
1. Download pre-trained FaceNet model weights and update `backend/models/facenet_model.py` to load them
2. Consider using alternative VGGFace implementations compatible with Keras 3.x, or downgrade to TensorFlow 2.13 with Keras 2.x

## Requirements

- Python 3.8+
- TensorFlow 2.13+
- OpenCV
- MTCNN for face detection
- FastAPI for backend
- Streamlit for frontend

## Troubleshooting

1. **Backend not starting**: Make sure port 8000 is available
2. **Frontend can't connect**: Ensure backend is running first
3. **Model loading errors**: Some models may require additional downloads on first run
4. **Memory issues**: Reduce image size or use smaller batch sizes

## License

This project is for educational purposes.

## Contributing

Feel free to submit issues and enhancement requests!

