import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq
from PIL import Image
import io
import base64

# Load environment variables
load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("❌ GROQ_API_KEY not found in .env file. Please add your API key.")
    st.stop()

client = Groq(api_key=api_key)

# Page configuration
st.set_page_config(
    page_title="StyleSense - Fashion AI",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .recommendation-box {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #667eea;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# App header
st.markdown('<div class="main-header">👗 StyleSense</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI-Powered Fashion Recommendation System</div>', unsafe_allow_html=True)

# Sidebar navigation
with st.sidebar:
    st.markdown("### 🎯 Navigation")
    page = st.radio(
        "Select a feature:",
        ["🏠 Home", "👔 Style Advisor", "📸 Image Analysis", "🎨 Outfit Recommendations", "📊 Trend Insights"]
    )

# Helper function to get AI recommendations
def get_ai_response(prompt, system_message="You are a professional fashion stylist and trend expert."):
    """Get response from Groq's Llama model"""
    try:
        message = client.messages.create(
            model="llama-3.1-8b-instant",
            max_tokens=1024,
            system=system_message,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text
    except Exception as e:
        st.error(f"Error getting AI response: {str(e)}")
        return None

# Page: Home
if page == "🏠 Home":
    st.markdown("## Welcome to StyleSense! 👋")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### What is StyleSense?
        
        StyleSense is an intelligent fashion recommendation platform powered by cutting-edge AI technology.
        
        **Key Features:**
        - 🎯 **Personalized Styling Advice** - Get outfit recommendations tailored to your preferences
        - 📸 **Image-Based Analysis** - Upload fashion images for detailed analysis and suggestions
        - 🎨 **Outfit Recommendations** - Discover complete outfit combinations that match your style
        - 📊 **Trend-Aware Suggestions** - Stay up-to-date with the latest fashion trends
        - 💬 **Interactive UI** - User-friendly interface for seamless interaction
        """)
    
    with col2:
        st.markdown("""
        ### How to Get Started:
        
        1. **Style Advisor**: Tell us about your style preferences, body type, and fashion goals
        2. **Image Analysis**: Upload fashion images to get AI-powered insights
        3. **Outfit Recommendations**: Get personalized outfit suggestions
        4. **Trend Insights**: Discover trending styles and how to wear them
        
        **Technology Stack:**
        - Built with Streamlit for interactive UI
        - Powered by Llama 3.1 8B model via Groq
        - Real-time AI analysis and recommendations
        """)
    
    st.divider()
    st.info("💡 **Tip**: Use the navigation menu on the left to explore different features!")

# Page: Style Advisor
elif page == "👔 Style Advisor":
    st.markdown("## 👔 Personal Style Advisor")
    st.markdown("Tell us about your style preferences, and we'll provide personalized guidance!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Your Profile")
        body_type = st.selectbox(
            "Body Type:",
            ["Select...", "Hourglass", "Pear", "Apple", "Rectangle", "Inverted Triangle"]
        )
        skin_tone = st.selectbox(
            "Skin Tone:",
            ["Select...", "Fair", "Medium", "Olive", "Dark"]
        )
        style_preference = st.multiselect(
            "Style Preferences:",
            ["Casual", "Formal", "Bohemian", "Minimalist", "Vintage", "Street", "Preppy", "Edgy"]
        )
    
    with col2:
        st.subheader("Additional Info")
        occasion = st.selectbox(
            "Primary Occasion:",
            ["Select...", "Work", "Casual", "Party", "Outdoor", "Date Night", "Gym"]
        )
        budget = st.selectbox(
            "Budget Range:",
            ["Select...", "Budget ($)", "Mid-range ($$)", "Premium ($$$)", "Luxury ($$$$)"]
        )
        color_preference = st.text_input("Favorite Colors (comma-separated):")
    
    if st.button("🎯 Get Personalized Styling Advice"):
        if body_type == "Select..." or skin_tone == "Select..." or occasion == "Select..." or budget == "Select...":
            st.warning("Please fill in all required fields!")
        else:
            with st.spinner("✨ AI is analyzing your style profile..."):
                prompt = f"""
                As a professional fashion stylist, provide detailed personalized styling advice for:
                
                Profile:
                - Body Type: {body_type}
                - Skin Tone: {skin_tone}
                - Style Preferences: {', '.join(style_preference) if style_preference else 'Not specified'}
                - Primary Occasion: {occasion}
                - Budget Range: {budget}
                - Favorite Colors: {color_preference if color_preference else 'Not specified'}
                
                Please provide:
                1. Personalized styling recommendations for this person
                2. Best fabric choices for their body type
                3. Color combinations that would work well
                4. Key pieces they should invest in
                5. Common styling mistakes to avoid
                """
                
                response = get_ai_response(prompt)
                if response:
                    st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
                    st.markdown(response)
                    st.markdown('</div>', unsafe_allow_html=True)

# Page: Image Analysis
elif page == "📸 Image Analysis":
    st.markdown("## 📸 Fashion Image Analysis")
    st.markdown("Upload a fashion image to get AI-powered analysis and styling recommendations!")
    
    uploaded_file = st.file_uploader("Choose a fashion image:", type=["jpg", "jpeg", "png", "webp"])
    
    if uploaded_file is not None:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            image = Image.open(uploaded_file)
            st.image(image, caption="Your Fashion Image", use_column_width=True)
        
        with col2:
            analysis_type = st.selectbox(
                "Select Analysis Type:",
                ["Overall Style Assessment", "Color Analysis", "Fit & Proportions", "Trend Evaluation"]
            )
            
            if st.button("🔍 Analyze Image"):
                with st.spinner("🤖 AI is analyzing your image..."):
                    prompt = f"""
                    You are analyzing a fashion image. Please provide a detailed analysis focusing on:
                    
                    Analysis Type: {analysis_type}
                    
                    Based on the image provided, please give:
                    1. Detailed observations about the outfit
                    2. Style category and classification
                    3. Strengths of the current styling
                    4. Areas for improvement
                    5. Specific recommendations for enhancement
                    6. Similar styles or alternatives to try
                    
                    Be specific and constructive in your feedback.
                    """
                    
                    response = get_ai_response(prompt)
                    if response:
                        st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
                        st.markdown(response)
                        st.markdown('</div>', unsafe_allow_html=True)

# Page: Outfit Recommendations
elif page == "🎨 Outfit Recommendations":
    st.markdown("## 🎨 Outfit Recommendations")
    st.markdown("Get AI-generated outfit combinations tailored to your needs!")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        occasion = st.selectbox(
            "Occasion:",
            ["Casual Day Out", "Work Meeting", "Date Night", "Party", "Weekend Brunch", "Beach", "Gym"]
        )
    
    with col2:
        season = st.selectbox(
            "Season:",
            ["Spring", "Summer", "Fall", "Winter"]
        )
    
    with col3:
        num_outfits = st.slider("Number of Outfits:", 1, 5, 3)
    
    st.divider()
    
    mood = st.text_input("Describe your mood or vibe (e.g., 'Professional yet stylish', 'Fun and adventurous'):")
    existing_pieces = st.text_area("Pieces you want to wear (e.g., 'blue jeans, white sneakers'):")
    
    if st.button("✨ Generate Outfit Combinations"):
        if not mood:
            st.warning("Please describe your mood or vibe!")
        else:
            with st.spinner("🎨 AI is creating outfit combinations..."):
                prompt = f"""
                Create {num_outfits} complete outfit combinations with these requirements:
                
                - Occasion: {occasion}
                - Season: {season}
                - Mood/Vibe: {mood}
                - Must include pieces: {existing_pieces if existing_pieces else 'No specific pieces required'}
                
                For each outfit, provide:
                1. Complete outfit breakdown (top, bottom, shoes, accessories)
                2. Color palette used
                3. Why this combination works
                4. Where to find similar pieces (budget-friendly options)
                5. Styling tips and tricks
                6. Occasions this outfit can be worn to
                
                Make the recommendations practical and achievable!
                """
                
                response = get_ai_response(prompt)
                if response:
                    st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
                    st.markdown(response)
                    st.markdown('</div>', unsafe_allow_html=True)

# Page: Trend Insights
elif page == "📊 Trend Insights":
    st.markdown("## 📊 Fashion Trend Insights")
    st.markdown("Stay updated with the latest fashion trends and how to incorporate them into your wardrobe!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        trend_category = st.selectbox(
            "Trend Category:",
            ["Overall Trends", "Color Trends", "Fabric Trends", "Style Trends", "Accessory Trends"]
        )
    
    with col2:
        season = st.selectbox(
            "Season:",
            ["Spring/Summer 2026", "Fall/Winter 2026", "Current Season"]
        )
    
    your_style = st.text_input("Your personal style (e.g., 'Minimalist', 'Bohemian'):")
    
    if st.button("🔥 Get Trend Insights"):
        with st.spinner("📈 AI is analyzing current trends..."):
            prompt = f"""
            Provide detailed insights about current fashion trends:
            
            Category: {trend_category}
            Season: {season}
            Personal Style: {your_style if your_style else 'Not specified - give general advice'}
            
            Please include:
            1. Top 3-5 trending items/styles right now
            2. Color palettes that are trending
            3. How to adapt these trends to your style
            4. Must-have pieces based on these trends
            5. Trends to avoid if you want a timeless look
            6. Prediction for the next seasonal trends
            7. Budget-friendly ways to follow these trends
            8. Brands and stores to check out
            
            Make it actionable and style-inclusive!
            """
            
            response = get_ai_response(prompt)
            if response:
                st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
                st.markdown(response)
                st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: #999; font-size: 0.9rem;">
✨ StyleSense - Powered by Groq & Llama 3.1 | Your AI Fashion Stylist
</div>
""", unsafe_allow_html=True)
