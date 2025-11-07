import streamlit as st
import os
import tempfile
from datetime import datetime
from services.whisper_service import WhisperService
from services.gemini_service import GeminiService
from services.zoom_service import ZoomService
from utils.email_generator import generate_email_body, create_mailto_link
from ui.styles import apply_custom_styles
from ui.components import render_summary, render_header, render_loading_animation, render_settings_panel

st.set_page_config(page_title="MeetingMind Pro - AI Meeting Intelligence", layout="wide")

apply_custom_styles()

if 'summary' not in st.session_state:
    st.session_state.summary = None
if 'transcript' not in st.session_state:
    st.session_state.transcript = None
if 'meeting_title' not in st.session_state:
    st.session_state.meeting_title = None
if 'attendees' not in st.session_state:
    st.session_state.attendees = []

@st.cache_resource
def get_services():
    return WhisperService(), GeminiService(), ZoomService()

whisper_service, gemini_service, zoom_service = get_services()

render_header()

# Sidebar with modern settings panel
with st.sidebar:
    render_settings_panel()
    
    # Zoom API Settings
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1));
                padding: 1.5rem; border-radius: 16px; margin-bottom: 1.5rem;">
        <h3 style="color: #667eea; font-weight: 700; margin-bottom: 1rem;">🔐 Zoom API</h3>
    </div>
    """, unsafe_allow_html=True)
    
    with st.expander("Configure Zoom Credentials", expanded=False):
        st.markdown("Get credentials from [Zoom Marketplace](https://marketplace.zoom.us/)")
        zoom_account_id = st.text_input("Account ID", type="password", key="zoom_acc", 
                                       placeholder="Enter your Zoom Account ID")
        zoom_client_id = st.text_input("Client ID", type="password", key="zoom_client",
                                      placeholder="Enter your Client ID")
        zoom_client_secret = st.text_input("Client Secret", type="password", key="zoom_secret",
                                          placeholder="Enter your Client Secret")
        if zoom_account_id and zoom_client_id and zoom_client_secret:
            zoom_service.configure(zoom_account_id, zoom_client_id, zoom_client_secret)
            st.success("✅ Zoom API Configured Successfully!")
    
    # AI Model Settings
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(240, 147, 251, 0.1), rgba(79, 172, 254, 0.1));
                padding: 1.5rem; border-radius: 16px; margin-bottom: 1.5rem; margin-top: 1.5rem;">
        <h3 style="color: #764ba2; font-weight: 700; margin-bottom: 1rem;">🤖 AI Models</h3>
    </div>
    """, unsafe_allow_html=True)
    
    with st.expander("Configure AI Models", expanded=False):
        st.markdown("Get your free API key from [Google AI Studio](https://aistudio.google.com/app/apikey)")
        
        gemini_api_key = st.text_input(
            "Gemini API Key", 
            type="password",
            key="gemini_key",
            placeholder="Enter your Gemini API key",
            help="Required for AI-powered meeting summaries"
        )
        
        gemini_model = st.selectbox(
            "Gemini Model",
            ["gemini-2.5-flash", "gemini-2.0-flash", "gemini-flash-latest", "gemini-pro-latest"],
            index=0,
            help="2.5-flash is the newest and fastest model (recommended)"
        )
        
        whisper_model = st.selectbox(
            "Whisper Model", 
            ["tiny", "base", "small", "medium", "large"], 
            index=2,
            help="Larger models = better accuracy but slower processing"
        )
        
        if st.button("💾 Save Model Settings", use_container_width=True):
            if gemini_api_key:
                gemini_service.configure(gemini_api_key, gemini_model)
                whisper_service.set_model(whisper_model)
                st.success("✅ Model settings saved!")
            else:
                st.error("❌ Please enter Gemini API key")
    
    # Service Status
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(34, 197, 94, 0.1), rgba(16, 185, 129, 0.1));
                padding: 1.5rem; border-radius: 16px; margin-top: 1.5rem;">
        <h3 style="color: #22c55e; font-weight: 700; margin-bottom: 1rem;">📊 Service Status</h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if gemini_service.check_connection():
            st.markdown("""
            <div style="background: linear-gradient(135deg, #d1fae5, #a7f3d0); 
                        padding: 0.8rem; border-radius: 12px; text-align: center;
                        font-weight: 700; color: #065f46;">
                🟢 Gemini Ready
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #fee2e2, #fecaca); 
                        padding: 0.8rem; border-radius: 12px; text-align: center;
                        font-weight: 700; color: #991b1b;">
                🔴 Gemini Not Configured
            </div>
            """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #d1fae5, #a7f3d0); 
                    padding: 0.8rem; border-radius: 12px; text-align: center;
                    font-weight: 700; color: #065f46;">
            🟢 Whisper Ready
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("💡 **Quick Tip:** Get your free Gemini API key from Google AI Studio to enable AI summaries.")

tab1, tab2 = st.tabs(["📥 Process Meeting", "📊 Summary"])

with tab1:
    # Modern input method selector
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0 1rem 0;">
        <h2 style="background: linear-gradient(135deg, #667eea, #764ba2); 
                   -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                   font-weight: 800; font-size: 2rem;">Choose Your Input Method</h2>
        <p style="color: #334155; font-size: 1.1rem; margin-top: 0.5rem; font-weight: 600;">
            Select how you'd like to provide your meeting recording
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    input_method = st.radio(
        "Input Method",
        ["🔗 Zoom Cloud Recording Link", "📁 Upload Meeting File"],
        horizontal=True,
        label_visibility="collapsed"
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if input_method == "🔗 Zoom Cloud Recording Link":
        # Modern card for Zoom input
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(102, 126, 234, 0.05), rgba(118, 75, 162, 0.05));
                    padding: 2rem; border-radius: 20px; border: 2px solid rgba(102, 126, 234, 0.2);
                    margin: 1rem 0;">
            <h3 style="color: #667eea; font-weight: 700; margin-bottom: 1rem;">🔗 Zoom Cloud Recording</h3>
            <p style="color: #334155; margin-bottom: 1.5rem; font-weight: 600;">
                📌 Paste your Zoom cloud recording link or meeting ID below to get started
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        zoom_link = st.text_input(
            "Meeting Link or ID",
            placeholder="https://zoom.us/rec/share/... or 123456789",
            help="You can paste the full URL or just the meeting ID",
            label_visibility="collapsed"
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 1, 2])
        with col1:
            process_zoom = st.button("🚀 Process Recording", use_container_width=True, type="primary")
        
        if process_zoom:
            if not zoom_link:
                st.error("❌ Please enter a Zoom link or meeting ID")
            elif not (zoom_account_id and zoom_client_id and zoom_client_secret):
                st.error("❌ Please configure Zoom API credentials in the sidebar first!")
            elif not gemini_service.check_connection():
                st.error("❌ Please configure Gemini API key in the sidebar first!")
            else:
                # Progress tracking
                progress_bar = st.progress(0)
                progress_text = st.empty()
                
                try:
                    # Step 1: Extract meeting ID (10%)
                    progress_text.text("🔍 Extracting meeting ID... (10%)")
                    progress_bar.progress(10)
                    meeting_id = zoom_service.extract_meeting_id(zoom_link)
                    
                    # Step 2: Fetch attendees (25%)
                    progress_text.text("👥 Fetching attendees... (25%)")
                    progress_bar.progress(25)
                    st.session_state.attendees = zoom_service.get_attendees(meeting_id)
                    
                    # Step 3: Get transcript (40%)
                    progress_text.text("📝 Looking for transcript... (40%)")
                    progress_bar.progress(40)
                    transcript = zoom_service.get_transcript(meeting_id)
                    
                    if not transcript:
                        progress_text.text("⚠️ Downloading recording... (50%)")
                        progress_bar.progress(50)
                        audio_file = zoom_service.download_recording(meeting_id)
                        
                        if audio_file:
                            progress_text.text("🎤 Transcribing with Whisper... (60%)")
                            progress_bar.progress(60)
                            
                            # Live transcription output
                            live_output = st.empty()
                            transcribed_data = {"text": ""}
                            
                            def stream_callback(text, start, end):
                                transcribed_data["text"] += text
                                # Show live output with timestamp
                                live_output.text_area(
                                    "🎤 Live Transcription",
                                    f"[{start:.1f}s - {end:.1f}s] {text}\n\n{transcribed_data['text'][-500:]}",
                                    height=150,
                                    disabled=True
                                )
                            
                            transcript = whisper_service.transcribe_streaming(audio_file, callback=stream_callback)
                            live_output.empty()  # Clear live output after completion
                            os.unlink(audio_file)
                        else:
                            raise Exception("Could not download recording")
                    else:
                        progress_bar.progress(60)
                    
                    # Step 4: Generate summary (80%)
                    progress_text.text("🤖 Generating AI summary with Gemini... (80%)")
                    progress_bar.progress(80)
                    st.session_state.transcript = transcript
                    st.session_state.summary = gemini_service.summarize(transcript)
                    st.session_state.meeting_title = f"Zoom Meeting {meeting_id}"
                    
                    # Step 5: Complete (100%)
                    progress_text.text("✅ Processing complete! (100%)")
                    progress_bar.progress(100)
                    
                    st.success("🎉 Meeting processed successfully!")
                    st.balloons()
                    
                    # Display results summary
                    st.markdown("---")
                    st.markdown("### 📊 Processing Results")
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("👥 Attendees", len(st.session_state.attendees))
                    with col2:
                        st.metric("📝 Transcript Length", f"{len(transcript)} chars")
                    with col3:
                        st.metric("✅ Status", "Complete")
                    
                    # Show attendees list
                    if st.session_state.attendees:
                        with st.expander("👥 View Attendees List", expanded=False):
                            for i, attendee in enumerate(st.session_state.attendees, 1):
                                st.write(f"{i}. {attendee}")
                    
                    # Show transcript preview
                    with st.expander("📄 View Transcript Preview", expanded=False):
                        st.text_area("Transcript", transcript[:500] + "...", height=150, disabled=True)
                    
                    st.info("👉 Go to the **Summary** tab to see the full AI-generated summary!")
                    
                except Exception as e:
                    progress_bar.progress(0)
                    progress_text.text("")
                    st.error(f"❌ Error: {str(e)}")
    
    else:
        # Modern card for file upload
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(240, 147, 251, 0.05), rgba(79, 172, 254, 0.05));
                    padding: 2rem; border-radius: 20px; border: 2px solid rgba(240, 147, 251, 0.2);
                    margin: 1rem 0;">
            <h3 style="color: #764ba2; font-weight: 700; margin-bottom: 1rem;">📁 Upload Meeting File</h3>
            <p style="color: #334155; margin-bottom: 1.5rem; font-weight: 600;">
                📌 Supported formats: MP4, M4A, WAV, MP3, AVI, MOV (Max: 500MB)
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader(
            "Choose a meeting recording file",
            type=['mp4', 'm4a', 'wav', 'mp3', 'avi', 'mov'],
            help="Maximum file size: 500MB",
            label_visibility="collapsed"
        )
        
        if uploaded_file:
            file_size_mb = uploaded_file.size / (1024 * 1024)
            st.success(f"✅ File loaded: {uploaded_file.name} ({file_size_mb:.1f} MB)")
            
            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2, col3 = st.columns([1, 1, 2])
            with col1:
                process_file = st.button("🚀 Process File", use_container_width=True, type="primary")
            
            if process_file:
                if not gemini_service.check_connection():
                    st.error("❌ Please configure Gemini API key in the sidebar first!")
                else:
                    # Progress tracking
                    progress_bar = st.progress(0)
                    progress_text = st.empty()
                    
                    try:
                        # Step 1: Save file (10%)
                        progress_text.text("💾 Saving file... (10%)")
                        progress_bar.progress(10)
                        suffix = os.path.splitext(uploaded_file.name)[1]
                        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                            tmp.write(uploaded_file.read())
                            tmp_path = tmp.name
                        
                        # Step 2: Transcribe (20% - 80%)
                        progress_text.text("🎤 Starting Whisper transcription... (20%)")
                        progress_bar.progress(20)
                        
                        # Live transcription output
                        live_output = st.empty()
                        transcribed_data = {"text": "", "count": 0}
                        
                        def stream_callback(text, start, end):
                            transcribed_data["text"] += text
                            transcribed_data["count"] += 1
                            
                            # Update progress based on segments (20% to 80%)
                            estimated_progress = min(20 + (transcribed_data["count"] * 2), 80)
                            progress_bar.progress(estimated_progress)
                            progress_text.text(f"🎤 Transcribing... ({estimated_progress}%)")
                            
                            # Show live output with timestamp and progress
                            live_output.markdown(f"""
                            <div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); 
                                        padding: 1rem; border-radius: 12px; border-left: 4px solid #22c55e;">
                                <strong>🎤 Live Transcription Progress</strong><br>
                                <div style="font-family: monospace; color: #059669; font-weight: 600; margin: 0.5rem 0;">
                                    Segment {transcribed_data["count"]} | Time: [{start:.1f}s - {end:.1f}s] | Progress: {estimated_progress}%
                                </div>
                                <div style="color: #000000; background: white; padding: 0.5rem; border-radius: 8px; margin: 0.5rem 0;">
                                    {text}
                                </div>
                                <small style="color: #64748b;">Recent text: {transcribed_data["text"][-200:]}</small>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        transcript = whisper_service.transcribe_streaming(tmp_path, callback=stream_callback)
                        live_output.empty()  # Clear live output after completion
                        os.unlink(tmp_path)
                        
                        # Step 3: Generate summary (90%)
                        progress_text.text("🤖 Generating AI summary with Gemini... (90%)")
                        progress_bar.progress(90)
                        st.session_state.transcript = transcript
                        st.session_state.summary = gemini_service.summarize(transcript)
                        st.session_state.meeting_title = uploaded_file.name
                        st.session_state.attendees = []  # No attendees for uploaded files
                        
                        # Step 4: Complete (100%)
                        progress_text.text("✅ Processing complete! (100%)")
                        progress_bar.progress(100)
                        
                        st.success("🎉 File processed successfully!")
                        st.balloons()
                        
                        # Display results summary
                        st.markdown("---")
                        st.markdown("### 📊 Processing Results")
                        
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("📁 File", uploaded_file.name)
                        with col2:
                            st.metric("📝 Transcript Length", f"{len(transcript)} chars")
                        with col3:
                            st.metric("✅ Status", "Complete")
                        
                        # Show transcript preview
                        with st.expander("📄 View Transcript Preview", expanded=False):
                            preview_text = transcript[:500] + "..." if len(transcript) > 500 else transcript
                            st.text_area("Transcript", preview_text, height=150, disabled=True)
                        
                        # Show summary preview
                        with st.expander("📊 View Summary Preview", expanded=False):
                            if st.session_state.summary:
                                st.write("**Agenda:**", st.session_state.summary.get('agenda', 'N/A'))
                                st.write("**Key Highlights:**", len(st.session_state.summary.get('highlights', [])))
                                st.write("**Action Items:**", len(st.session_state.summary.get('action_items', [])))
                        
                        st.info("👉 Go to the **Summary** tab to see the full AI-generated summary!")
                        
                    except Exception as e:
                        progress_bar.progress(0)
                        progress_text.text("")
                        st.error(f"❌ Error: {str(e)}")
                        if 'tmp_path' in locals() and os.path.exists(tmp_path):
                            os.unlink(tmp_path)

with tab2:
    if st.session_state.summary:
        # Summary header
        st.markdown("""
        <div style="text-align: center; padding: 2rem 0 1rem 0;">
            <h2 style="background: linear-gradient(135deg, #667eea, #764ba2); 
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       font-weight: 800; font-size: 2.5rem;">📊 Meeting Summary</h2>
            <p style="color: #000000; font-size: 1.1rem; margin-top: 0.5rem; font-weight: 700;">
                AI-powered insights from your meeting
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        render_summary(st.session_state.summary, st.session_state.attendees)
        
        # Email section with modern design
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(34, 197, 94, 0.05), rgba(16, 185, 129, 0.05));
                    padding: 2rem; border-radius: 20px; border: 2px solid rgba(34, 197, 94, 0.2);
                    margin: 2rem 0;">
            <h3 style="color: #22c55e; font-weight: 700; margin-bottom: 0.5rem;">📧 Share Summary</h3>
            <p style="color: #000000; font-weight: 700;">Send this summary via email with one click</p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([2, 1, 2])
        with col2:
            if st.button("📧 Open Email Client", use_container_width=True, type="primary"):
                email_body = generate_email_body(
                    st.session_state.summary, 
                    st.session_state.meeting_title
                )
                subject = f"Meeting Summary - {st.session_state.meeting_title}"
                mailto_link = create_mailto_link("", "", subject, email_body)
                st.markdown(
                    f'<a href="{mailto_link}" target="_blank" style="display:none" id="email-link">Email</a>',
                    unsafe_allow_html=True
                )
                st.markdown(
                    '<script>document.getElementById("email-link").click();</script>',
                    unsafe_allow_html=True
                )
                st.success("✅ Email client opened!")
        
        # Transcript section with modern design
        st.markdown("<br>", unsafe_allow_html=True)
        with st.expander("📄 View Full Transcript", expanded=False):
            if st.session_state.transcript:
                st.markdown("""
                <div style="background: rgba(248, 250, 252, 0.5); padding: 1rem; 
                            border-radius: 12px; border: 1px solid #e2e8f0;">
                """, unsafe_allow_html=True)
                st.text_area(
                    "Full Transcript",
                    value=st.session_state.transcript,
                    height=300,
                    disabled=True,
                    label_visibility="collapsed"
                )
                st.markdown("</div>", unsafe_allow_html=True)
    else:
        # Modern empty state
        st.markdown("""
        <div style="text-align: center; padding: 4rem 2rem;">
            <div style="font-size: 5rem; margin-bottom: 1rem; animation: float 3s ease-in-out infinite;">
                🎯
            </div>
            <h2 style="background: linear-gradient(135deg, #667eea, #764ba2); 
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       font-weight: 800; font-size: 2rem; margin-bottom: 1rem;">
                No Summary Yet
            </h2>
            <p style="color: #000000; font-size: 1.2rem; margin-bottom: 2rem; font-weight: 700;">
                Process a meeting to see AI-powered insights here
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Quick start guide with modern cards
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(102, 126, 234, 0.05), rgba(118, 75, 162, 0.05));
                    padding: 2rem; border-radius: 20px; margin: 2rem 0;">
            <h3 style="color: #667eea; font-weight: 700; margin-bottom: 1.5rem; text-align: center;">
                🚀 Quick Start Guide
            </h3>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div style="background: white; padding: 1.5rem; border-radius: 16px; 
                        box-shadow: 0 4px 16px rgba(0,0,0,0.1); height: 100%;
                        transition: transform 0.3s ease;">
                <div style="font-size: 2.5rem; text-align: center; margin-bottom: 1rem;">⚙️</div>
                <h4 style="color: #667eea; font-weight: 700; text-align: center; margin-bottom: 1rem;">
                    Configure Settings
                </h4>
                <ul style="color: #000000; line-height: 1.8; font-weight: 600;">
                    <li>Add Zoom API credentials (optional)</li>
                    <li>Add Gemini API key (required)</li>
                    <li>Select AI models</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="background: white; padding: 1.5rem; border-radius: 16px; 
                        box-shadow: 0 4px 16px rgba(0,0,0,0.1); height: 100%;
                        transition: transform 0.3s ease;">
                <div style="font-size: 2.5rem; text-align: center; margin-bottom: 1rem;">📥</div>
                <h4 style="color: #764ba2; font-weight: 700; text-align: center; margin-bottom: 1rem;">
                    Process Meeting
                </h4>
                <ul style="color: #000000; line-height: 1.8; font-weight: 600;">
                    <li>Paste Zoom recording link</li>
                    <li>Or upload audio/video file</li>
                    <li>Click Process button</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div style="background: white; padding: 1.5rem; border-radius: 16px; 
                        box-shadow: 0 4px 16px rgba(0,0,0,0.1); height: 100%;
                        transition: transform 0.3s ease;">
                <div style="font-size: 2.5rem; text-align: center; margin-bottom: 1rem;">📊</div>
                <h4 style="color: #22c55e; font-weight: 700; text-align: center; margin-bottom: 1rem;">
                    View Results
                </h4>
                <ul style="color: #000000; line-height: 1.8; font-weight: 600;">
                    <li>Review AI summary</li>
                    <li>Send via email</li>
                    <li>Export transcript</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
