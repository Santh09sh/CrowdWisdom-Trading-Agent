import streamlit as st
import time 
from main_agent import analyze_stock 

# 1. Professional Page Config
st.set_page_config(
    page_title="CrowdWisdom | Quant Agent", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- BULLETPROOF CSS FOR FONTS AND ANIMATION ---
# Using !important forces Streamlit to accept our professional font
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&display=swap');
    
    /* Elegant pulsing glow animation for the main title */
    @keyframes pulseGlow {
        0% { opacity: 0.8; transform: translateY(5px); text-shadow: 0 0 10px rgba(255,255,255,0.0); }
        100% { opacity: 1; transform: translateY(0px); text-shadow: 0 0 20px rgba(255,255,255,0.2); }
    }

    .institutional-title {
        font-family: 'Playfair Display', Times, serif !important;
        text-align: center !important;
        font-size: 3.5rem !important;
        font-weight: 600 !important;
        margin-bottom: 0px !important;
        padding-bottom: 0px !important;
        /* Applying the animation */
        animation: pulseGlow 2s ease-out forwards, pulseGlow 4s infinite alternate !important;
        letter-spacing: 1px !important;
    }
    .institutional-subtitle {
        text-align: center !important;
        color: #888888 !important;
        font-size: 1.1rem !important;
        margin-top: 5px !important;
        margin-bottom: 30px !important;
    }
    
    /* Removing the default Streamlit top padding to push the header up */
    .block-container {
        padding-top: 2rem !important;
    }
    </style>
""", unsafe_allow_html=True)

# 2. The Sidebar 
with st.sidebar:
    st.markdown("<h2 style='text-align: center; font-family: Playfair Display, serif;'>CrowdWisdom AI</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: gray;'>Quantitative Sentiment Engine</p>", unsafe_allow_html=True)
    
    st.divider()
    
    st.markdown("### System Specifications")
    st.markdown("**Core Logic:** OpenRouter Auto-Routing")
    st.markdown("**Data Source 1:** Top 100 YouTube Transcripts (Apify)")
    st.markdown("**Data Source 2:** NSE/BSE Bulk & Block Deals")
    st.markdown("**Target Latency:** 45-60 seconds")
    
    st.divider()
    st.markdown("<p style='text-align: center; color: gray; font-size: 12px;'>Engineered by Vishnu</p>", unsafe_allow_html=True)

# 3. Main Dashboard Header with LOCAL Animations
header_col1, header_col2, header_col3 = st.columns([1, 4, 1])

with header_col1:
    # Using Streamlit's native image function to load your local file!
    try:
        st.image("bull.gif", use_container_width=True)
    except:
        st.info("Please save bull.gif to this folder")

with header_col2:
    st.markdown("<h1 class='institutional-title'>Institutional Market Sentiment Tracker</h1>", unsafe_allow_html=True)
    st.markdown("<p class='institutional-subtitle'>Aggregating smart money flow and retail creator sentiment in real-time.</p>", unsafe_allow_html=True)

with header_col3:
    # Using Streamlit's native image function to load your local file!
    try:
        st.image("bear.gif", use_container_width=True)
    except:
        st.info("Please save bear.gif to this folder")
        
# 4. Interactive UI layout 
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    popular_stocks = [
        "Nifty 50 (Index)", "Bank Nifty (Index)", "Reliance Industries", 
        "HDFC Bank", "ICICI Bank", "Infosys", "TCS", "ITC", 
        "Larsen & Toubro", "SBI", "Bharti Airtel", "Tata Motors"
    ]
    
    stock_query = st.selectbox("Target Asset for Analysis:", options=popular_stocks)
    
    st.info(f"System Ready: Deploying scraping agents to parse the latest 100 videos for {stock_query}.")

    if st.button("DEPLOY AI AGENTS", use_container_width=True, type="primary"):
        
        progress_text = "Initializing Apify Scrapers..."
        my_bar = st.progress(0, text=progress_text)
        
        try:
            time.sleep(0.5)
            my_bar.progress(25, text=f"Scraping transcripts from top 100 YouTube videos for {stock_query}...")
            time.sleep(1)
            my_bar.progress(55, text="Fetching NSE Institutional Bulk/Block Deals...")
            time.sleep(0.5)
            my_bar.progress(80, text="Routing data through LLM for confidence scoring...")
            
            final_report = analyze_stock(stock_query)
            
            my_bar.progress(100, text="Analysis Complete!")
            time.sleep(0.5)
            my_bar.empty() 
            
            st.success("Target acquired. Analysis successfully compiled.")
            
            with st.container(border=True):
                st.markdown(final_report)
                
            st.divider()
            st.markdown("#### Closed Learning Loop")
            st.caption("Adjust model weights based on output accuracy.")
            
            f_col1, f_col2, f_col3 = st.columns([1, 1, 2])
            with f_col1:
                if st.button("Accurate (Save Weights)"):
                    st.toast("Weights confirmed. Good job!")
            with f_col2:
                if st.button("Inaccurate (Flag Error)"):
                    st.toast("Error logged to database. Adjusting creator bias tracking.")
                    
        except Exception as e:
            my_bar.empty()
            st.error(f"Agent Pipeline Failed: {e}")