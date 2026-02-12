import streamlit as st
import os
from dotenv import load_dotenv
from data_processing import load_data, preprocess_data, display_data_analysis
from recommendation import display_product_recommendation

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="GenAI Commerce | Smart Recommendations",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern UI
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    h1, h2, h3 {
        color: #00bcd4 !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .stButton>button {
        background-color: #00bcd4;
        color: white;
        border-radius: 20px;
        padding: 10px 24px;
        border: none;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #0097a7;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        transform: translateY(-2px);
    }
    .css-1v0mbdj {
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .card {
        background-color: #1e2130;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

def main():
    """
    Main function to run the Streamlit app.
    """
    # Header with a modern touch
    col1, col2 = st.columns([1, 4])
    with col1:
        st.image("https://cdn-icons-png.flaticon.com/512/3081/3081559.png", width=100) # Placeholder icon
    with col2:
        st.title("GenAI Commerce Engine")
        st.markdown("### Next-Gen Product Discovery powered by Gemini")

    # Load data
    dataset_path = os.path.join(os.path.dirname(__file__), 'flipkart_com-ecommerce_sample.csv')
    
    with st.spinner("Initializing Data Engine..."):
        df = load_data(dataset_path)
    
    if df is not None:
        refined_df = preprocess_data(df)

        # Sidebar navigation
        st.sidebar.title("Navigation")
        option = st.sidebar.radio(
            "Go to", 
            ("Dashboard", "AI Recommendations"),
            index=1 # Default to Recommendations for better UX
        )
        
        st.sidebar.markdown("---")
        st.sidebar.info(
            "**About**\n"
            "This system uses RAG + Google Gemini to understand your needs semantically.\n"
            "Dataset: Flipkart E-commerce"
        )

        if option == "Dashboard":
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            display_data_analysis(refined_df)
            st.markdown("</div>", unsafe_allow_html=True)
            
        elif option == "AI Recommendations":
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            display_product_recommendation(refined_df)
            st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.error("Failed to load dataset. Please check the file path.")

if __name__ == '__main__':
    main()