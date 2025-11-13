import streamlit as st
from src.frontend.greetings import get_greeting
import random

def api_key_auth():
    """Enhanced API key authentication page - DO NOT call st.set_page_config here"""
    
    #  ENHANCED GREETING FROM MAX 
    if 'greeted' not in st.session_state:
        st.session_state['greeted'] = False
    
    if not st.session_state['greeted']:
        greeting_text = get_greeting()
        st.markdown(
            f"""
            <div style='text-align:center; font-size:28px; margin:50px 0; padding:30px; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            color: white; border-radius:20px; box-shadow: 0 8px 16px rgba(0,0,0,0.2);'>
                {greeting_text}
            </div>
            """, 
            unsafe_allow_html=True
        )
        st.session_state['greeted'] = True
    
    #  API KEY INPUT SECTION 
    st.markdown(
        """
        <div style='text-align:center; margin:40px 0;'>
            <h3 style='color:#333; margin-bottom:20px;'>🔑 Get Started with MAX</h3>
            <p style='color:#666; font-size:16px;'>Enter your Groq API key to unlock MAX's full potential</p>
        </div>
        """, 
        unsafe_allow_html=True
    )
    
    # Initialize session state for API key
    if 'api_key' not in st.session_state:
        st.session_state['api_key'] = ''
    
    # Center the API key input
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        api_key = st.text_input(
            "Groq API Key",
            type="password",
            value=st.session_state.get('api_key', ''),
            placeholder="Enter your API key here...",
            help="Get a free API key at https://console.groq.com",
            key="api_key_input"
        )
        
        # Update session state
        st.session_state['api_key'] = api_key
        
        if st.button("🚀 Start Chatting with MAX", use_container_width=True):
            if api_key.strip():
                st.success("✅ API key saved! MAX is preparing to assist you...")
                st.balloons()
                # Return True to indicate successful authentication
                return True
            else:
                st.error("❌ Please enter a valid API key first!")
                return False
    
    #  HELP SECTION 
    st.markdown(
        """
        <div style='text-align:center; margin:60px 0; padding:20px; 
        background-color:#f8f9fa; border-radius:10px;'>
            <h4 style='color:#495057; margin-bottom:15px;'>
                📋 How to get your API key:
            </h4>
            <ol style='text-align:left; color:#6c757d; max-width:500px; margin:0 auto;'>
                <li>Visit <a href='https://console.groq.com' target='_blank'>console.groq.com</a></li>
                <li>Sign up for a free account</li>
                <li>Navigate to the API Keys section</li>
                <li>Create a new API key</li>
                <li>Copy and paste it above</li>
            </ol>
        </div>
        """, 
        unsafe_allow_html=True
    )
    