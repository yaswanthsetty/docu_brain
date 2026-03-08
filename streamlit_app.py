"""
Docu-Brain - Professional Document Intelligence Platform
A privacy-first RAG system with modern UI/UX
"""
import streamlit as st
import requests
from pathlib import Path
import time
from datetime import datetime

# Configuration
API_BASE_URL = "http://localhost:8000"

# Page config with professional theme
st.set_page_config(
    page_title="Docu-Brain | AI Document Intelligence",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "Docu-Brain - Privacy-first document intelligence platform"
    }
)

# Professional Custom CSS
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Container - Light Background */
    .stApp {
        background: linear-gradient(135deg, #f0f4ff 0%, #e8effc 100%);
    }
    
    .main .block-container {
        padding: 2rem;
        max-width: 1200px;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2563eb 0%, #1e40af 100%);
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3 {
        color: white !important;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #1e293b !important;
        font-weight: 600;
    }
    
    /* Status Cards */
    .status-card {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
    }
    
    .status-card h3, .status-card p {
        color: white !important;
        margin: 0.25rem 0;
    }
    
    .status-card-error {
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
    }
    
    .status-card-error h3, .status-card-error p {
        color: white !important;
        margin: 0.25rem 0;
    }
    
    /* ALL Chat Messages - Base Style */
    [data-testid="stChatMessage"] {
        background: white !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        margin: 1rem 0 !important;
        border: 1px solid #e2e8f0 !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08) !important;
    }
    
    /* Chat Message Text */
    [data-testid="stChatMessage"] p,
    [data-testid="stChatMessage"] div {
        color: #1e293b !important;
        font-size: 1rem !important;
        line-height: 1.6 !important;
    }
    
    /* User Messages (with avatar 👤) */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
        border: none !important;
    }
    
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) p,
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) div,
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) span {
        color: white !important;
    }
    
    /* Assistant Messages */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
        background: #f8fafc !important;
        border-left: 4px solid #10b981 !important;
    }
    
    /* Source Cards */
    .source-card {
        background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 100%);
        color: white !important;
        padding: 1.25rem;
        border-radius: 10px;
        margin: 0.75rem 0;
    }
    
    .source-card strong,
    .source-card em,
    .source-card * {
        color: white !important;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        box-shadow: 0 2px 8px rgba(99, 102, 241, 0.3) !important;
        transition: all 0.2s !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4) !important;
    }
    
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
    }
    
    /* File Uploader */
    [data-testid="stFileUploader"] {
        background: white;
        border: 2px dashed #cbd5e1;
        border-radius: 12px;
        padding: 1.5rem;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #6366f1;
        background: #f8fafc;
    }
    
    /* Chat Input */
    [data-testid="stChatInput"] textarea {
        border: 2px solid #e2e8f0 !important;
        border-radius: 12px !important;
        background: white !important;
        color: #1e293b !important;
        font-size: 1rem !important;
        padding: 1rem !important;
    }
    
    [data-testid="stChatInput"] textarea:focus {
        border-color: #6366f1 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
    }
    
    /* Stats Cards */
    .stat-card {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
    }
    
    .stat-value {
        font-size: 2rem;
        font-weight: 700;
        color: white;
    }
    
    .stat-label {
        font-size: 0.9rem;
        color: rgba(255,255,255,0.9);
    }
    
    /* Document Items */
    .doc-item {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 4px solid #6366f1;
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    /* Sidebar Logo */
    .sidebar-logo {
        text-align: center;
        padding: 1rem 0 2rem 0;
        border-bottom: 2px solid rgba(255,255,255,0.2);
        margin-bottom: 2rem;
    }
    
    .sidebar-logo h1 {
        color: white !important;
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .sidebar-logo p {
        color: rgba(255,255,255,0.9) !important;
        font-size: 0.9rem;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: #f1f5f9 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        color: #334155 !important;
    }
    
    /* Metrics */
    [data-testid="stMetric"] {
        background: white;
        padding: 1rem;
        border-radius: 8px;
    }
    
    [data-testid="stMetricValue"] {
        color: #1e293b !important;
        font-size: 1.5rem !important;
        font-weight: 700 !important;
    }
    
    /* Info/Warning/Error Messages */
    .stInfo, .stSuccess, .stWarning, .stError {
        border-radius: 10px !important;
        padding: 1rem !important;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

def check_backend_health():
    """Check if the backend is healthy"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            return data["status"] == "healthy", data
        return False, None
    except Exception as e:
        return False, str(e)

def upload_document(file):
    """Upload a PDF document to the backend"""
    try:
        files = {"file": (file.name, file, "application/pdf")}
        response = requests.post(f"{API_BASE_URL}/upload-doc", files=files, timeout=300)
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, response.json().get("detail", "Upload failed")
    except Exception as e:
        return False, str(e)

def ask_question(question):
    """Send a question to the backend"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/chat",
            json={"question": question},
            timeout=120
        )
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, response.json().get("detail", "Query failed")
    except Exception as e:
        return False, str(e)

# Sidebar
with st.sidebar:
    # Logo and branding
    st.markdown("""
        <div class="sidebar-logo">
            <h1>🧠 Docu-Brain</h1>
            <p>AI Document Intelligence</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Health check with modern status card
    st.markdown("### 📊 System Status")
    is_healthy, health_data = check_backend_health()
    
    if is_healthy:
        st.markdown("""
            <div class="status-card">
                <h3>✅ All Systems Operational</h3>
                <p style="margin-top: 0.5rem;">Ready to process your documents</p>
            </div>
        """, unsafe_allow_html=True)
        
        with st.expander("🔍 View System Details"):
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Qdrant", "Online" if health_data["qdrant_connected"] else "Offline")
                st.metric("Ollama", "Online" if health_data["ollama_connected"] else "Offline")
            with col2:
                if health_data.get("models_available"):
                    for model, available in health_data["models_available"].items():
                        st.metric(model, "✓" if available else "✗")
    else:
        st.markdown("""
            <div class="status-card-error">
                <h3>⚠️ System Offline</h3>
                <p style="margin-top: 0.5rem;">Please start Docker services</p>
            </div>
        """, unsafe_allow_html=True)
        st.code("docker-compose up -d", language="bash")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Document upload section with better UI
    st.markdown("### 📤 Upload Documents")
    uploaded_file = st.file_uploader(
        "Drop your PDF here or click to browse",
        type="pdf",
        help="Upload PDF documents for AI-powered analysis",
        label_visibility="collapsed"
    )
    
    if uploaded_file:
        st.info(f"📄 **{uploaded_file.name}**\n\n📦 Size: {uploaded_file.size / 1024:.1f} KB")
        
        if st.button("🚀 Process Document", use_container_width=True, type="primary"):
            with st.spinner("🔄 Processing your document..."):
                success, result = upload_document(uploaded_file)
                if success:
                    st.success(f"✅ {result['message']}")
                    st.balloons()
                    st.info(f"📊 Created {result['chunks_created']} intelligent chunks")
                    if result['filename'] not in st.session_state.uploaded_files:
                        st.session_state.uploaded_files.append(result['filename'])
                    st.rerun()
                else:
                    st.error(f"❌ {result}")
    
    # Uploaded files list with modern cards
    if st.session_state.uploaded_files:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 📚 Document Library")
        
        for idx, filename in enumerate(st.session_state.uploaded_files, 1):
            st.markdown(f"""
                <div class="doc-item">
                    <span style="font-size: 1.5rem;">📄</span>
                    <div style="flex: 1;">
                        <strong>{filename}</strong><br>
                        <small style="color: #64748b;">Document #{idx}</small>
                    </div>
                </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Action buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    with col2:
        if st.button("🔄 Refresh", use_container_width=True):
            st.rerun()
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Info section with modern styling
    st.markdown("### ℹ️ Features")
    features = [
        ("🔒", "100% Private", "All data stays on your machine"),
        ("⚡", "GPU Accelerated", "Powered by NVIDIA technology"),
        ("🤖", "Llama3 AI", "State-of-the-art language model"),
        ("📊", "Smart Chunking", "Intelligent document processing")
    ]
    
    for icon, title, desc in features:
        st.markdown(f"""
            <div style="padding: 0.75rem; margin: 0.5rem 0;">
                <span style="font-size: 1.5rem; margin-right: 0.5rem;">{icon}</span>
                <strong>{title}</strong><br>
                <small style="color: rgba(255,255,255,0.8);">{desc}</small>
            </div>
        """, unsafe_allow_html=True)

# Main content area with hero section
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown("""
        <div style="text-align: center; padding: 2rem 0;">
            <h1 style="font-size: 3rem; margin-bottom: 1rem;">💬 Document Intelligence</h1>
            <p style="font-size: 1.2rem; color: #64748b; margin-bottom: 2rem;">
                Ask anything about your documents. Get instant, AI-powered answers.
            </p>
        </div>
    """, unsafe_allow_html=True)

# Statistics dashboard
if st.session_state.messages or st.session_state.uploaded_files:
    st.markdown("### 📈 Session Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div class="stat-card">
                <div class="stat-label">📄 Documents</div>
                <div class="stat-value">{}</div>
            </div>
        """.format(len(st.session_state.uploaded_files)), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="stat-card">
                <div class="stat-label">💬 Messages</div>
                <div class="stat-value">{}</div>
            </div>
        """.format(len(st.session_state.messages)), unsafe_allow_html=True)
    
    with col3:
        questions = len([m for m in st.session_state.messages if m["role"] == "user"])
        st.markdown("""
            <div class="stat-card">
                <div class="stat-label">❓ Questions</div>
                <div class="stat-value">{}</div>
            </div>
        """.format(questions), unsafe_allow_html=True)
    
    with col4:
        answers = len([m for m in st.session_state.messages if m["role"] == "assistant"])
        st.markdown("""
            <div class="stat-card">
                <div class="stat-label">✨ Answers</div>
                <div class="stat-value">{}</div>
            </div>
        """.format(answers), unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)

# Chat interface
if not st.session_state.messages:
    # Empty state with suggestions
    st.markdown("### 💡 Get Started")
    st.markdown("Try asking questions like:")
    
    suggestions = [
        "📝 What is the main topic of this document?",
        "📊 Summarize the key findings",
        "🔍 What does the document say about [specific topic]?",
        "📈 List the main conclusions"
    ]
    
    cols = st.columns(2)
    for idx, suggestion in enumerate(suggestions):
        with cols[idx % 2]:
            if st.button(suggestion, use_container_width=True):
                st.session_state.temp_question = suggestion.split("] ")[1] if "]" in suggestion else suggestion[2:]
                st.rerun()

# Display chat messages with modern styling
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
        st.markdown(message["content"])
        
        if message["role"] == "assistant" and "sources" in message:
            if message["sources"]:
                with st.expander(f"📖 View {len(message['sources'])} Source(s)"):
                    for idx, source in enumerate(message["sources"], 1):
                        st.markdown(f"""
                            <div class="source-card">
                                <strong>📄 Source {idx}:</strong> {source['source']} • Page {source['page']}<br><br>
                                <em>"{source['content']}"</em>
                            </div>
                        """, unsafe_allow_html=True)
            
            if "time" in message:
                st.caption(f"⏱️ Answered in {message['time']:.1f}s")

# Chat input with better UX
if "temp_question" in st.session_state:
    prompt = st.session_state.temp_question
    del st.session_state.temp_question
else:
    prompt = st.chat_input("💭 Ask me anything about your documents...", key="chat_input")

if prompt:
    if not st.session_state.uploaded_files:
        st.warning("⚠️ Please upload at least one document first to start chatting!")
    else:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)
        
        # Get AI response
        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("🔮 Analyzing your documents..."):
                start_time = time.time()
                success, result = ask_question(prompt)
                elapsed = time.time() - start_time
                
                if success:
                    st.markdown(result["answer"])
                    
                    # Store response with sources and timing
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": result["answer"],
                        "sources": result.get("source_documents", []),
                        "time": elapsed
                    })
                    
                    # Display sources with modern cards
                    if result.get("source_documents"):
                        with st.expander(f"📖 View {len(result['source_documents'])} Source(s)"):
                            for idx, source in enumerate(result["source_documents"], 1):
                                st.markdown(f"""
                                    <div class="source-card">
                                        <strong>📄 Source {idx}:</strong> {source['source']} • Page {source['page']}<br><br>
                                        <em>"{source['content']}"</em>
                                    </div>
                                """, unsafe_allow_html=True)
                    
                    st.caption(f"⏱️ Answered in {elapsed:.1f}s")
                else:
                    error_msg = f"❌ Error: {result}"
                    st.error(error_msg)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_msg,
                        "time": elapsed
                    })

# Footer with modern styling
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
    <div style="text-align: center; padding: 3rem 0 2rem 0; border-top: 1px solid #e2e8f0; margin-top: 3rem;">
        <h2 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                   -webkit-background-clip: text; 
                   -webkit-text-fill-color: transparent; 
                   background-clip: text; 
                   margin-bottom: 1rem;">
            🧠 Docu-Brain
        </h2>
        <p style="color: #64748b; font-size: 1.1rem; margin-bottom: 0.5rem;">
            Privacy-First Document Intelligence Platform
        </p>
        <p style="color: #94a3b8; font-size: 0.9rem;">
            Powered by Llama3, Qdrant & FastAPI • 100% Local & Secure 🔒
        </p>
        <div style="margin-top: 1.5rem; font-size: 0.85rem; color: #94a3b8;">
            <span style="margin: 0 1rem;">⚡ GPU Accelerated</span>
            <span style="margin: 0 1rem;">🚀 Real-time Processing</span>
            <span style="margin: 0 1rem;">📚 Multi-document Support</span>
        </div>
    </div>
""", unsafe_allow_html=True)
