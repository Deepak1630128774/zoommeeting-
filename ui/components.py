import streamlit as st
from typing import Dict, List

def render_header():
    """Render the main header of the application"""
    st.markdown('<h1 class="main-header">MeetingMind Pro</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Enterprise-Grade AI Meeting Intelligence & Analytics Platform</p>', unsafe_allow_html=True)

def render_summary(summary: Dict, attendees: List[str] = None):
    """
    Render the meeting summary in a beautiful format
    
    Args:
        summary: Dictionary containing meeting summary data
        attendees: List of meeting attendees
    """
    
    # Agenda Section
    st.markdown("""
    <div class="summary-section">
        <div class="summary-title">📋 Meeting Agenda</div>
        <div class="summary-content">{}</div>
    </div>
    """.format(summary.get('agenda', 'No agenda provided')), unsafe_allow_html=True)
    
    # Highlights Section
    st.markdown('<div class="summary-section">', unsafe_allow_html=True)
    st.markdown('<div class="summary-title">💡 Key Discussion Highlights</div>', unsafe_allow_html=True)
    
    highlights = summary.get('highlights', [])
    if highlights:
        for i, highlight in enumerate(highlights, 1):
            st.markdown(f"""
            <div class="highlight-item">
                <strong>#{i}</strong> {highlight}
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<div class="summary-content">No highlights available</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Action Items Section
    st.markdown('<div class="summary-section">', unsafe_allow_html=True)
    st.markdown('<div class="summary-title">✅ Action Items</div>', unsafe_allow_html=True)
    
    action_items = summary.get('action_items', [])
    if action_items:
        for i, item in enumerate(action_items, 1):
            st.markdown(f"""
            <div class="action-item">
                <strong>Action {i}:</strong> {item}
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<div class="summary-content">No action items identified</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Decisions Section
    st.markdown('<div class="summary-section">', unsafe_allow_html=True)
    st.markdown('<div class="summary-title">🎯 Key Decisions</div>', unsafe_allow_html=True)
    
    decisions = summary.get('decisions', [])
    if decisions:
        for i, decision in enumerate(decisions, 1):
            st.markdown(f"""
            <div class="decision-item">
                <strong>Decision {i}:</strong> {decision}
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<div class="summary-content">No key decisions recorded</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Summary Paragraph
    st.markdown("""
    <div class="summary-section">
        <div class="summary-title">📝 Executive Summary</div>
        <div class="summary-content">{}</div>
    </div>
    """.format(summary.get('summary', 'No summary available')), unsafe_allow_html=True)
    
    # Attendees Section
    if attendees and len(attendees) > 0:
        st.markdown('<div class="summary-section">', unsafe_allow_html=True)
        st.markdown('<div class="summary-title">👥 Meeting Attendees</div>', unsafe_allow_html=True)
        
        attendee_html = ""
        for attendee in attendees:
            attendee_html += f'<span class="attendee-badge">👤 {attendee}</span>'
        
        st.markdown(attendee_html, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

def render_email_preview(email_body: str):
    """
    Render email preview section
    
    Args:
        email_body: The formatted email body text
    """
    st.markdown("### 📧 Email Preview")
    
    col1, col2 = st.columns(2)
    
    with col1:
        to_email = st.text_input("To:", placeholder="recipient@example.com")
    
    with col2:
        cc_email = st.text_input("CC:", placeholder="cc@example.com (optional)")
    
    st.text_area("Email Body:", value=email_body, height=400)
    
    return to_email, cc_email

def render_loading_animation(message: str = "Processing..."):
    """
    Render a custom loading animation
    
    Args:
        message: Loading message to display
    """
    st.markdown(f"""
    <div class="loading-container">
        <div style="text-align: center;">
            <div class="loading-dots">
                <div class="loading-dot"></div>
                <div class="loading-dot"></div>
                <div class="loading-dot"></div>
            </div>
            <p style="margin-top: 1rem; color: #667eea; font-weight: 600; font-size: 1.1rem;">{message}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_settings_panel():
    """Render the settings panel in sidebar with modern design"""
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0;">
        <div style="font-size: 3rem; animation: float 3s ease-in-out infinite;">⚙️</div>
        <h2 style="background: linear-gradient(135deg, #667eea, #764ba2); 
                   -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                   font-weight: 800; margin-top: 0.5rem;">Settings</h2>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
