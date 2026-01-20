"""
Streamlit Frontend for Face Recognition App - Modern ChatGPT-like UI
"""
import streamlit as st
import requests
import numpy as np
from PIL import Image
import io
import cv2

# Page configuration
st.set_page_config(
    page_title="Face Recognition AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern ChatGPT-like design
st.markdown("""
<style>
    /* Main styling */
    .main {
        padding-top: 2rem;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        text-align: center;
    }
    
    .main-header p {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1.1rem;
        text-align: center;
        margin-top: 0.5rem;
    }
    
    /* Card styling */
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        margin-bottom: 1.5rem;
        border: 1px solid #e0e0e0;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    
    .feature-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    }
    
    /* Status badge */
    .status-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 600;
        margin: 0.5rem 0;
    }
    
    .status-online {
        background: #10b981;
        color: white;
    }
    
    .status-offline {
        background: #ef4444;
        color: white;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s;
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: #f8f9fa;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: #f0f0f0;
        border-radius: 8px 8px 0 0;
        padding: 12px 24px;
        font-weight: 600;
        color: #000000 !important;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
    }
    
    .stTabs [aria-selected="false"] {
        color: #000000 !important;
    }
    
    /* Upload area styling */
    .uploadedFile {
        border: 2px dashed #667eea;
        border-radius: 12px;
        padding: 2rem;
        text-align: center;
        background: #f8f9ff;
    }
    
    /* Result cards */
    .result-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    /* Progress bar styling */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# API endpoint
API_URL = "http://localhost:8000"

def check_api_health():
    """Check if API is running"""
    try:
        response = requests.get(f"{API_URL}/")
        return response.status_code == 200, response.json() if response.status_code == 200 else None
    except:
        return False, None

def detect_faces_api(image_file):
    """Call face detection API"""
    files = {"file": image_file}
    response = requests.post(f"{API_URL}/detect-faces", files=files)
    return response.json() if response.status_code == 200 else None

def extract_embeddings_api(image_file, model="facenet"):
    """Call embedding extraction API"""
    files = {"file": image_file}
    data = {"model": model}
    response = requests.post(f"{API_URL}/extract-embeddings", files=files, data=data)
    return response.json() if response.status_code == 200 else None

def compare_faces_api(image1_file, image2_file, model="facenet"):
    """Call face comparison API"""
    files = {"file1": image1_file, "file2": image2_file}
    data = {"model": model}
    response = requests.post(f"{API_URL}/compare-faces", files=files, data=data)
    return response.json() if response.status_code == 200 else None

def draw_face_boxes(image, faces):
    """Draw bounding boxes on image"""
    img_array = np.array(image)
    img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
    
    for face in faces:
        x, y, w, h = face['x'], face['y'], face['w'], face['h']
        cv2.rectangle(img_bgr, (x, y), (x + w, y + h), (0, 255, 0), 3)
    
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    return Image.fromarray(img_rgb)

# Modern Header
st.markdown("""
<div class="main-header">
    <h1>🤖 Face Recognition AI</h1>
    <p>Advanced face recognition powered by FaceNet & VGGFace CNN models</p>
</div>
""", unsafe_allow_html=True)

# Check API health
api_healthy, api_info = check_api_health()

# Sidebar with modern design
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    st.markdown("---")
    
    model_choice = st.selectbox(
        "**Select AI Model**",
        ["facenet", "vggface"],
        help="Choose between FaceNet or VGGFace model",
        index=0
    )
    
    st.markdown("---")
    
    # API Status
    st.markdown("### 📊 System Status")
    if api_healthy:
        st.markdown('<span class="status-badge status-online">🟢 API Online</span>', unsafe_allow_html=True)
        if api_info:
            with st.expander("View API Details"):
                st.json(api_info)
    else:
        st.markdown('<span class="status-badge status-offline">🔴 API Offline</span>', unsafe_allow_html=True)
        st.error("⚠️ Backend API is not running")
        st.code("cd backend && python main.py", language="bash")
        st.stop()
    
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.9rem; padding: 1rem;">
        <p>Powered by</p>
        <p style="font-weight: 600; color: #667eea;">FaceNet & VGGFace</p>
    </div>
    """, unsafe_allow_html=True)

# Main tabs with modern styling
tab1, tab2, tab3 = st.tabs(["🔍 Face Detection", "📊 Extract Embeddings", "🔄 Compare Faces"])

# Tab 1: Face Detection
with tab1:
    st.markdown("### 🎯 Detect Faces in Images")
    st.markdown("Upload an image and let our AI detect all faces automatically")
    st.markdown("---")
    
    uploaded_file = st.file_uploader(
        "**Upload Image**",
        type=['jpg', 'jpeg', 'png'],
        key="detect_upload",
        help="Supported formats: JPG, JPEG, PNG"
    )
    
    if uploaded_file is not None:
        col1, col2 = st.columns([1, 1], gap="large")
        
        with col1:
            st.markdown("#### 📷 Original Image")
            image = Image.open(uploaded_file)
            st.image(image, use_container_width=True, caption="Your uploaded image")
        
        with col2:
            st.markdown("#### 🔍 Detection Results")
            if st.button("🔎 Detect Faces", key="detect_btn", use_container_width=True):
                with st.spinner("🔄 Analyzing image with AI..."):
                    uploaded_file.seek(0)
                    result = detect_faces_api(uploaded_file)
                    
                    if result:
                        num_faces = result['num_faces']
                        if num_faces > 0:
                            st.success(f"✅ **{num_faces} face(s) detected!**")
                            
                            # Draw bounding boxes
                            image_with_boxes = draw_face_boxes(image, result['faces'])
                            st.image(image_with_boxes, use_container_width=True, caption="Detected faces highlighted")
                            
                            # Display face details in cards
                            for i, face in enumerate(result['faces']):
                                with st.expander(f"📍 Face {i+1} Details", expanded=False):
                                    col_a, col_b = st.columns(2)
                                    with col_a:
                                        st.metric("X Position", face['x'])
                                        st.metric("Width", face['w'])
                                    with col_b:
                                        st.metric("Y Position", face['y'])
                                        st.metric("Height", face['h'])
                        else:
                            st.warning("⚠️ No faces detected in this image")
                    else:
                        st.error("❌ Failed to detect faces. Please try again.")

# Tab 2: Extract Embeddings
with tab2:
    st.markdown(f"### 🧠 Extract Face Embeddings")
    st.markdown(f"Generate high-dimensional face embeddings using **{model_choice.upper()}** AI model")
    st.markdown("---")
    
    uploaded_file = st.file_uploader(
        "**Upload Image**",
        type=['jpg', 'jpeg', 'png'],
        key="embed_upload"
    )
    
    if uploaded_file is not None:
        col1, col2 = st.columns([1, 1], gap="large")
        
        with col1:
            st.markdown("#### 📷 Input Image")
            image = Image.open(uploaded_file)
            st.image(image, use_container_width=True)
        
        with col2:
            st.markdown("#### 📊 Embedding Analysis")
            if st.button("🧬 Extract Embeddings", key="embed_btn", use_container_width=True):
                with st.spinner(f"🔄 Processing with {model_choice.upper()} model..."):
                    uploaded_file.seek(0)
                    result = extract_embeddings_api(uploaded_file, model_choice)
                    
                    if result and result['num_faces'] > 0:
                        st.success(f"✅ **Embeddings extracted for {result['num_faces']} face(s)**")
                        
                        for i, emb_data in enumerate(result['embeddings']):
                            with st.expander(f"📐 Face {i+1} Embedding Analysis", expanded=True):
                                # Key metrics
                                col_m1, col_m2, col_m3 = st.columns(3)
                                embedding = np.array(emb_data['embedding'])
                                
                                with col_m1:
                                    st.metric("Dimension", len(emb_data['embedding']))
                                with col_m2:
                                    st.metric("Mean", f"{embedding.mean():.4f}")
                                with col_m3:
                                    st.metric("Std Dev", f"{embedding.std():.4f}")
                                
                                # Statistics
                                st.markdown("**📈 Statistics**")
                                col_s1, col_s2 = st.columns(2)
                                with col_s1:
                                    st.write(f"**Min:** {embedding.min():.4f}")
                                    st.write(f"**Max:** {embedding.max():.4f}")
                                with col_s2:
                                    st.write(f"**Bounding Box:**")
                                    st.write(f"X: {emb_data['bbox']['x']}, Y: {emb_data['bbox']['y']}")
                                    st.write(f"W: {emb_data['bbox']['w']}, H: {emb_data['bbox']['h']}")
                                
                                # Embedding preview
                                with st.expander("🔬 View Embedding Vector (First 50 values)"):
                                    st.code(str(emb_data['embedding'][:50]) + " ...", language="python")
                    elif result and result['num_faces'] == 0:
                        st.warning("⚠️ No faces detected in this image")
                    else:
                        st.error("❌ Failed to extract embeddings. Please try again.")

# Tab 3: Compare Faces
with tab3:
    st.markdown("### 🔄 Compare Two Faces")
    st.markdown(f"Compare two faces and get similarity scores using **{model_choice.upper()}** model")
    st.markdown("---")
    
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("#### 📷 Image 1")
        image1_file = st.file_uploader(
            "**Upload first image**",
            type=['jpg', 'jpeg', 'png'],
            key="compare_img1"
        )
        if image1_file:
            image1 = Image.open(image1_file)
            st.image(image1, use_container_width=True, caption="First face")
    
    with col2:
        st.markdown("#### 📷 Image 2")
        image2_file = st.file_uploader(
            "**Upload second image**",
            type=['jpg', 'jpeg', 'png'],
            key="compare_img2"
        )
        if image2_file:
            image2 = Image.open(image2_file)
            st.image(image2, use_container_width=True, caption="Second face")
    
    if image1_file and image2_file:
        st.markdown("---")
        if st.button("🔄 Compare Faces", key="compare_btn", use_container_width=True):
            with st.spinner(f"🔄 Comparing faces using {model_choice.upper()}..."):
                image1_file.seek(0)
                image2_file.seek(0)
                result = compare_faces_api(image1_file, image2_file, model_choice)
                
                if result:
                    similarity = result['similarity']
                    is_match = result['is_match']
                    
                    # Results header
                    st.markdown("### 📊 Comparison Results")
                    st.markdown("---")
                    
                    # Key metrics in cards
                    col1, col2, col3 = st.columns(3, gap="medium")
                    with col1:
                        st.markdown("""
                        <div class="metric-card">
                            <h3 style="margin: 0; color: #667eea;">Similarity</h3>
                            <h2 style="margin: 0.5rem 0; color: #333;">{:.2%}</h2>
                        </div>
                        """.format(similarity), unsafe_allow_html=True)
                    with col2:
                        match_color = "#10b981" if is_match else "#ef4444"
                        match_text = "✅ Match" if is_match else "❌ No Match"
                        st.markdown("""
                        <div class="metric-card">
                            <h3 style="margin: 0; color: #667eea;">Result</h3>
                            <h2 style="margin: 0.5rem 0; color: {};">{}</h2>
                        </div>
                        """.format(match_color, match_text), unsafe_allow_html=True)
                    with col3:
                        st.markdown("""
                        <div class="metric-card">
                            <h3 style="margin: 0; color: #667eea;">Threshold</h3>
                            <h2 style="margin: 0.5rem 0; color: #333;">60%</h2>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown("---")
                    
                    # Progress bar
                    st.markdown("**Similarity Score Visualization**")
                    similarity_clamped = max(0.0, min(1.0, similarity))
                    st.progress(similarity_clamped)
                    st.caption(f"Similarity: {similarity:.4f} ({similarity*100:.2f}%)")
                    
                    # Interpretation with styled messages
                    st.markdown("---")
                    if similarity > 0.8:
                        st.markdown("""
                        <div class="result-card" style="border-left-color: #10b981;">
                            <h4 style="color: #10b981; margin: 0 0 0.5rem 0;">🎉 Very High Similarity</h4>
                            <p style="margin: 0; color: #666;">These faces are very likely the same person.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    elif similarity > 0.6:
                        st.markdown("""
                        <div class="result-card" style="border-left-color: #3b82f6;">
                            <h4 style="color: #3b82f6; margin: 0 0 0.5rem 0;">✅ Good Similarity</h4>
                            <p style="margin: 0; color: #666;">These faces might be the same person.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    elif similarity > 0.4:
                        st.markdown("""
                        <div class="result-card" style="border-left-color: #f59e0b;">
                            <h4 style="color: #f59e0b; margin: 0 0 0.5rem 0;">⚠️ Moderate Similarity</h4>
                            <p style="margin: 0; color: #666;">These faces might be different people.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown("""
                        <div class="result-card" style="border-left-color: #ef4444;">
                            <h4 style="color: #ef4444; margin: 0 0 0.5rem 0;">❌ Low Similarity</h4>
                            <p style="margin: 0; color: #666;">These faces are likely different people.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Detailed results
                    with st.expander("🔬 View Detailed Technical Data"):
                        st.json(result)
                else:
                    st.error("❌ Failed to compare faces. Please ensure both images contain detectable faces.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem; color: #666;">
    <p style="margin: 0; font-size: 0.9rem;">
        <strong>Face Recognition AI</strong> | Powered by FaceNet & VGGFace | Built with ❤️
    </p>
</div>
""", unsafe_allow_html=True)
