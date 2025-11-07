import streamlit as st

def apply_custom_styles():
    """Apply custom CSS styles to the Streamlit app with modern animations and design"""
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
        
        /* Global Styles */
        * {
            font-family: 'Inter', sans-serif;
        }
        
        /* Enhanced Text Readability - Pure Black */
        .stMarkdown, p, li, span, div {
            color: #000000 !important;
        }
        
        label {
            color: #000000 !important;
            font-weight: 700 !important;
        }
        
        /* Force black text on all elements */
        .element-container, .stMarkdown p, .stMarkdown li {
            color: #000000 !important;
        }
        
        /* Animated Background */
        .stApp {
            background: linear-gradient(-45deg, #667eea, #764ba2, #f093fb, #4facfe);
            background-size: 400% 400%;
            animation: gradientShift 15s ease infinite;
        }
        
        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        /* Main Content Area with Glassmorphism */
        .main .block-container {
            background: rgba(255, 255, 255, 0.98);
            backdrop-filter: blur(20px);
            border-radius: 30px;
            padding: 2.5rem;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
            animation: fadeInUp 0.8s ease-out;
        }
        
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        /* Main Header - Pure Black */
        .main-header {
            font-size: 4rem;
            font-weight: 900;
            color: #000000;
            text-align: center;
            margin-bottom: 0.5rem;
            padding: 1rem 0;
            animation: float 3s ease-in-out infinite;
            letter-spacing: -2px;
        }
        
        @keyframes gradientFlow {
            0%, 100% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
        }
        
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
        }
        
        .sub-header {
            text-align: center;
            color: #000000;
            font-size: 1.3rem;
            margin-bottom: 2.5rem;
            font-weight: 700;
            animation: fadeIn 1s ease-out 0.3s both;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        
        /* Summary Sections with Enhanced Glassmorphism */
        .summary-section {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            padding: 2rem;
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.3);
            margin: 1.5rem 0;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            animation: slideIn 0.6s ease-out;
            position: relative;
            overflow: hidden;
        }
        
        .summary-section::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
            transition: left 0.5s;
        }
        
        .summary-section:hover::before {
            left: 100%;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateX(-30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        .summary-section:hover {
            transform: translateY(-8px) scale(1.02);
            box-shadow: 0 16px 48px rgba(102, 126, 234, 0.25);
            border-color: rgba(102, 126, 234, 0.5);
        }
        
        .summary-title {
            font-size: 1.6rem;
            font-weight: 800;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 1.2rem;
            display: flex;
            align-items: center;
            gap: 0.7rem;
        }
        
        .summary-content {
            color: #000000;
            line-height: 1.8;
            font-size: 1.05rem;
            font-weight: 600;
        }
        
        /* Action Items with Pulse Animation */
        .action-item {
            background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
            padding: 1.3rem;
            border-radius: 16px;
            margin: 1rem 0;
            border-left: 5px solid #f59e0b;
            box-shadow: 0 4px 16px rgba(245, 158, 11, 0.15);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            animation: slideInLeft 0.5s ease-out;
        }
        
        @keyframes slideInLeft {
            from {
                opacity: 0;
                transform: translateX(-20px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        .action-item:hover {
            transform: translateX(10px) scale(1.03);
            box-shadow: 0 8px 24px rgba(245, 158, 11, 0.3);
            border-left-width: 8px;
        }
        
        /* Decision Items with Glow Effect */
        .decision-item {
            background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%);
            padding: 1.3rem;
            border-radius: 16px;
            margin: 1rem 0;
            border-left: 5px solid #3b82f6;
            box-shadow: 0 4px 16px rgba(59, 130, 246, 0.15);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            animation: slideInRight 0.5s ease-out;
        }
        
        @keyframes slideInRight {
            from {
                opacity: 0;
                transform: translateX(20px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        .decision-item:hover {
            transform: translateX(10px) scale(1.03);
            box-shadow: 0 8px 24px rgba(59, 130, 246, 0.3);
            border-left-width: 8px;
        }
        
        /* Highlight Items */
        .highlight-item {
            background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
            padding: 1.3rem;
            border-radius: 16px;
            margin: 1rem 0;
            border-left: 5px solid #22c55e;
            box-shadow: 0 4px 16px rgba(34, 197, 94, 0.15);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            animation: scaleIn 0.5s ease-out;
        }
        
        @keyframes scaleIn {
            from {
                opacity: 0;
                transform: scale(0.9);
            }
            to {
                opacity: 1;
                transform: scale(1);
            }
        }
        
        .highlight-item:hover {
            transform: scale(1.05);
            box-shadow: 0 8px 24px rgba(34, 197, 94, 0.3);
        }
        
        /* Attendee Badges with Pop Animation */
        .attendee-badge {
            display: inline-block;
            background: linear-gradient(135deg, #e0e7ff 0%, #c7d2fe 100%);
            color: #3730a3;
            padding: 0.6rem 1.3rem;
            border-radius: 50px;
            margin: 0.4rem;
            font-size: 1rem;
            font-weight: 700;
            box-shadow: 0 4px 12px rgba(55, 48, 163, 0.2);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            animation: popIn 0.4s ease-out;
        }
        
        @keyframes popIn {
            0% {
                opacity: 0;
                transform: scale(0);
            }
            50% {
                transform: scale(1.1);
            }
            100% {
                opacity: 1;
                transform: scale(1);
            }
        }
        
        .attendee-badge:hover {
            transform: scale(1.15) rotate(5deg);
            box-shadow: 0 8px 20px rgba(55, 48, 163, 0.4);
        }
        
        /* Enhanced Buttons with Ripple Effect */
        .stButton>button {
            width: 100%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 1rem 2rem;
            font-weight: 700;
            font-size: 1.1rem;
            border-radius: 16px;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
            position: relative;
            overflow: hidden;
        }
        
        .stButton>button::before {
            content: '';
            position: absolute;
            top: 50%;
            left: 50%;
            width: 0;
            height: 0;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.3);
            transform: translate(-50%, -50%);
            transition: width 0.6s, height 0.6s;
        }
        
        .stButton>button:hover::before {
            width: 300px;
            height: 300px;
        }
        
        .stButton>button:hover {
            transform: translateY(-5px) scale(1.05);
            box-shadow: 0 12px 32px rgba(102, 126, 234, 0.6);
        }
        
        .stButton>button:active {
            transform: translateY(-2px) scale(1.02);
        }
        
        /* Tabs with Smooth Transitions */
        .stTabs [data-baseweb="tab-list"] {
            gap: 1rem;
            background: rgba(255, 255, 255, 0.5);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 0.5rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            padding: 1rem 2rem;
            font-weight: 700;
            font-size: 1.1rem;
            border-radius: 12px;
            transition: all 0.3s ease;
        }
        
        .stTabs [data-baseweb="tab"]:hover {
            background: rgba(102, 126, 234, 0.1);
            transform: translateY(-2px);
        }
        
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #667eea, #764ba2) !important;
            color: white !important;
        }
        
        /* File Uploader with Drag Animation */
        .stFileUploader {
            border: 3px dashed #cbd5e1;
            border-radius: 20px;
            padding: 3rem;
            background: linear-gradient(135deg, #f8fafc 0%, #ffffff 100%);
            transition: all 0.3s ease;
        }
        
        .stFileUploader:hover {
            border-color: #667eea;
            background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
            transform: scale(1.02);
        }
        
        /* Sidebar with Glassmorphism */
        [data-testid="stSidebar"] {
            background: rgba(255, 255, 255, 0.98) !important;
            backdrop-filter: blur(20px) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.3);
        }
        
        /* Loading Spinner */
        .stSpinner > div {
            border-top-color: #667eea !important;
            border-right-color: #764ba2 !important;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        /* Custom Loading Animation */
        .loading-container {
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 3rem;
        }
        
        .loading-dots {
            display: flex;
            gap: 0.5rem;
        }
        
        .loading-dot {
            width: 15px;
            height: 15px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea, #764ba2);
            animation: bounce 1.4s infinite ease-in-out;
        }
        
        .loading-dot:nth-child(1) { animation-delay: -0.32s; }
        .loading-dot:nth-child(2) { animation-delay: -0.16s; }
        
        @keyframes bounce {
            0%, 80%, 100% { transform: scale(0); }
            40% { transform: scale(1); }
        }
        
        /* Success/Error Messages with Slide Animation */
        .stSuccess {
            background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
            border-left: 5px solid #10b981;
            border-radius: 16px;
            animation: slideInRight 0.5s ease-out;
        }
        
        .stError {
            background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
            border-left: 5px solid #ef4444;
            border-radius: 16px;
            animation: shake 0.5s ease-out;
        }
        
        @keyframes shake {
            0%, 100% { transform: translateX(0); }
            25% { transform: translateX(-10px); }
            75% { transform: translateX(10px); }
        }
        
        .stInfo {
            background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%);
            border-left: 5px solid #3b82f6;
            border-radius: 16px;
        }
        
        /* Expander with Smooth Animation */
        .streamlit-expanderHeader {
            font-weight: 700;
            font-size: 1.1rem;
            background: rgba(248, 250, 252, 0.8);
            backdrop-filter: blur(10px);
            border-radius: 12px;
            padding: 1rem;
            transition: all 0.3s ease;
        }
        
        .streamlit-expanderHeader:hover {
            background: rgba(102, 126, 234, 0.1);
            transform: translateX(5px);
        }
        
        /* Input Fields */
        .stTextInput>div>div>input {
            border-radius: 12px;
            border: 2px solid #e2e8f0;
            padding: 0.75rem;
            transition: all 0.3s ease;
        }
        
        .stTextInput>div>div>input:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        /* Selectbox */
        .stSelectbox>div>div {
            border-radius: 12px;
            transition: all 0.3s ease;
        }
        
        /* Progress Bar - Enhanced */
        .stProgress {
            margin: 2rem 0;
        }
        
        .stProgress > div > div {
            background: linear-gradient(90deg, #667eea, #764ba2, #f093fb);
            background-size: 200% 100%;
            animation: progressFlow 2s linear infinite;
            height: 20px !important;
            border-radius: 10px;
        }
        
        .stProgress > div {
            background: rgba(102, 126, 234, 0.1);
            border-radius: 10px;
        }
        
        @keyframes progressFlow {
            0% { background-position: 0% 0%; }
            100% { background-position: 200% 0%; }
        }
        
        /* Progress Text */
        .stProgress + div {
            text-align: center;
            font-size: 1.1rem;
            font-weight: 700;
            color: #000000;
            margin-top: 0.5rem;
        }
        
        /* Scrollbar Styling */
        ::-webkit-scrollbar {
            width: 10px;
            height: 10px;
        }
        
        ::-webkit-scrollbar-track {
            background: rgba(241, 245, 249, 0.5);
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: linear-gradient(135deg, #667eea, #764ba2);
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: linear-gradient(135deg, #764ba2, #667eea);
        }
    </style>
    """, unsafe_allow_html=True)
