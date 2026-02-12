
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st
from ast import literal_eval

@st.cache_data
def load_data(dataset_path):
    """
    Load the dataset from the specified path.
    """
    try:
        return pd.read_csv(dataset_path)
    except Exception as e:
        st.error(f"Error loading dataset: {e}")
        return None

def extract_primary_category(product_category_tree):
    try:
        if isinstance(product_category_tree, str):
            tree = literal_eval(product_category_tree)
            if tree:
                return tree[0].split('>>')[0].strip()
        return None
    except:
        return None

def extract_primary_image(image_str):
    try:
        images = literal_eval(image_str)
        if images and isinstance(images, list):
            return images[0]
        return None
    except:
        return "https://via.placeholder.com/150"

def determine_gender(product_name, description):
    keywords_women = ['women', 'woman', 'female', 'girls', 'girl', 'ladies', 'lady', 'her']
    keywords_men = ['men', 'man', 'male', 'boys', 'boy', 'gentlemen', 'his']
    
    text = f"{str(product_name).lower()} {str(description).lower()}"
    if any(k in text for k in keywords_women):
        return 'Women'
    elif any(k in text for k in keywords_men):
        return 'Men'
    return 'Unisex'

def preprocess_data(df):
    """
    Preprocess dataframe with necessary cleaning
    """
    st.info("Preprocessing dataset...")
    df['primary_category'] = df['product_category_tree'].apply(extract_primary_category)
    df['primary_image_link'] = df['image'].apply(extract_primary_image)
    df['gender'] = df.apply(lambda x: determine_gender(x['product_name'], x['description']), axis=1)

    columns = ['pid', 'product_url', 'product_name', 'primary_category',
               'retail_price', 'discounted_price', 'primary_image_link',
               'description', 'brand', 'gender']
    
    # Ensure columns exist
    existing_cols = [c for c in columns if c in df.columns]
    refined_df = df[existing_cols].copy()
    
    refined_df = refined_df.dropna(subset=['primary_category', 'retail_price', 'discounted_price'])
    # Calculate discount percentage
    refined_df['discount_percentage'] = ((refined_df['retail_price'] - refined_df['discounted_price']) / refined_df['retail_price']) * 100
    
    st.success("Data ready!")
    return refined_df

def display_data_analysis(refined_df):
    st.header("📊 E-commerce Analytics Dashboard")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Products", f"{len(refined_df):,}")
    col2.metric("Avg Discount", f"{refined_df['discount_percentage'].mean():.1f}%")
    col3.metric("Avg Price", f"₹{refined_df['discounted_price'].mean():.0f}")
    col4.metric("Brands", f"{refined_df['brand'].nunique()}")

    st.markdown("---")

    # Layout for charts
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("💰 Price Distribution by Top Categories")
        top_cats = refined_df['primary_category'].value_counts().nlargest(8).index
        top_cat_df = refined_df[refined_df['primary_category'].isin(top_cats)]
        
        fig1, ax1 = plt.subplots(figsize=(10, 6))
        # Set dark background for matplotlib
        plt.style.use('dark_background')
        sns.boxplot(x='retail_price', y='primary_category', data=top_cat_df, ax=ax1, palette="viridis")
        ax1.set_xlabel('Price (₹)', color='white')
        ax1.set_ylabel('')
        ax1.grid(color='gray', linestyle=':', linewidth=0.5, alpha=0.3)
        st.pyplot(fig1)

    with c2:
        st.subheader("🏷️ Discount Strategy Analysis")
        fig2, ax2 = plt.subplots(figsize=(10, 6))
        plt.style.use('dark_background')
        sns.histplot(refined_df['discount_percentage'], bins=30, kde=True, ax=ax2, color="#00bcd4")
        ax2.set_xlabel('Discount %', color='white')
        ax2.set_ylabel('Count', color='white')
        ax2.grid(color='gray', linestyle=':', linewidth=0.5, alpha=0.3)
        st.pyplot(fig2)

    st.markdown("---")
    st.subheader("🏆 Top Brands")
    top_brands = refined_df['brand'].value_counts().head(10)
    st.bar_chart(top_brands)