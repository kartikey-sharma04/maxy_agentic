import streamlit as st
from datetime import datetime

from src.frontend.api_key_auth import api_key_auth
from src.frontend.header import render_header
from src.frontend.sidebar import render_sidebar
from src.frontend.chat_ui import render_Chat_UI

# PAGE CONFIG
st.set_page_config(
    page_title="MAX - Agentic Chatbot", 
    layout="centered",  
    initial_sidebar_state="expanded",
    page_icon="🌐"
)

def main():
    """Main application entry point"""
    
    render_header()

#  DISPLAY DATE
    now = datetime.now()
    current_date = now.strftime("%B %d, %Y")  # MONTH--DAY--YEAR

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(
            f"<p style='text-align:center; color:#555; font-size:18px;'>{current_date}</p>",
            unsafe_allow_html=True
        )

    #  AUTHENTICATE API KEY
    if 'authenticated' not in st.session_state:
        st.session_state['authenticated'] = False
    if 'api_key' not in st.session_state:
        st.session_state['api_key'] = ''
    
    # # Check authentication status
    if not st.session_state.get('authenticated') or not st.session_state.get('api_key'):
        # Show authentication page
        auth_result = api_key_auth()
        if auth_result and st.session_state.get('api_key'):
            st.session_state['authenticated'] = True
            st.rerun()
        else:
            st.stop()  # Stop execution until authenticated
    
    # IF USER IS AUTHENTICATED, SHOW MAIN INTERFACE
    render_sidebar()
    render_Chat_UI()
    
 

if __name__ == "__main__":
    main()
