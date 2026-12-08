
import streamlit as st
import tensorflow as tf
import numpy as np
import json
from PIL import Image, ImageOps

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="RE:SOURCE | Smart Waste AI",
    page_icon="♻️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# =========================================================
# 2. BRAND COLORS & CUSTOM CSS
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --forest: #102A20;
    --green: #1E5638;
    --lime: #B7F36B;
    --paper: #F5F5EF;
    --ink: #18251D;
    --muted: #758178;
    --line: #DDE3D9;
}

.stApp {
    background: var(--paper);
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 850px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.brand {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 2.5rem;
}

.brand-icon {
    width: 48px;
    height: 48px;
    background: var(--forest);
    color: var(--lime);
    display: flex;
    justify-content: center;
    align-items: center;
    border-radius: 14px;
    font-size: 26px;
}

.brand-name {
    font-size: 21px;
    font-weight: 800;
    letter-spacing: -0.8px;
    color: var(--forest);
    line-height: 1.2;
}

.brand-subtitle {
    font-family: 'DM Mono', monospace;
    color: var(--muted);
    font-size: 9px;
    letter-spacing: 2px;
    margin-top: 5px;
}

.hero {
    background: var(--forest);
    color: white;
    padding: 38px;
    border-radius: 18px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}

.hero-label {
    color: var(--lime);
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 2px;
    margin-bottom: 18px;
}

.hero h1 {
    color: white;
    font-size: clamp(32px, 6vw, 49px);
    line-height: 1.08;
    font-weight: 800;
    letter-spacing: -2px;
    margin: 0 0 15px 0;
}

.hero p {
    color: #D3DED4;
    font-size: 14px;
    line-height: 1.7;
    max-width: 470px;
    margin: 0;
}

.section-label {
    font-family: 'DM Mono', monospace;
    color: var(--green);
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 500;
    margin: 30px 0 12px 0;
}

.section-heading {
    color: var(--forest);
    font-size: 23px;
    font-weight: 800;
    letter-spacing: -0.8px;
    margin-bottom: 6px;
}

.section-description {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.6;
    margin-bottom: 18px;
}

div[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #AAB9A9;
    border-radius: 12px;
    padding: 15px;
}

div[data-testid="stFileUploader"] section {
    background: transparent;
}

div[data-testid="stFileUploader"] button {
    border-radius: 7px;
    font-family: 'DM Sans', sans-serif;
}

div[data-testid="stButton"] button {
    background: var(--green);
    color: white;
    border: 1px solid var(--green);
    border-radius: 8px;
    padding: 12px 25px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 700;
    transition: all 0.2s ease;
}

div[data-testid="stButton"] button:hover {
    background: var(--forest);
    border-color: var(--forest);
    color: var(--lime);
}

.result-card {
    background: white;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 25px;
    margin-top: 20px;
}

.result-tag {
    color: var(--green);
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.result-category {
    color: var(--forest);
    font-size: 34px;
    font-weight: 800;
    letter-spacing: -1.3px;
    margin-bottom: 5px;
}

.confidence {
    color: var(--green);
    font-size: 30px;
    font-weight: 800;
}

.confidence-caption {
    color: var(--muted);
    font-size: 11px;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.recommendation {
    background: #EAF1E8;
    border-left: 4px solid var(--green);
    padding: 18px 20px;
    border-radius: 5px 10px 10px 5px;
    margin-top: 22px;
}

.recommendation-title {
    color: var(--forest);
    font-weight: 800;
    font-size: 14px;
    margin-bottom: 8px;
}

.recommendation-text {
    color: #526357;
    font-size: 13px;
    line-height: 1.7;
    margin: 0;
}

.footer {
    border-top: 1px solid var(--line);
    margin-top: 45px;
    padding-top: 18px;
    display: flex;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
    color: var(--muted);
    font-family: 'DM Mono', monospace;
    font-size: 9px;
    letter-spacing: 1px;
}

div[data-testid="stImage"] img {
    border-radius: 12px;
}

@media (max-width: 600px) {
    .block-container {
        padding: 1.5rem 1rem 2rem 1rem;
    }
    .hero {
        padding: 27px;
    }
    .result-card {
        padding: 19px;
    }
}
            

            /* =========================================
   TYPOGRAPHY UPGRADE — LARGER & READABLE
========================================= */

/* General app typography */
.stApp,
.stApp p,
.stApp label,
.stApp li,
.stApp [data-testid="stMarkdownContainer"] {
    font-size: 18px !important;
    line-height: 1.7 !important;
}

/* Main page title */
h1 {
    font-size: 48px !important;
    line-height: 1.15 !important;
    font-weight: 800 !important;
}

/* Section headings */
h2 {
    font-size: 30px !important;
    line-height: 1.3 !important;
    font-weight: 800 !important;
}

h3 {
    font-size: 24px !important;
    line-height: 1.4 !important;
    font-weight: 700 !important;
}

/* Hero description */
.hero p {
    font-size: 18px !important;
    line-height: 1.8 !important;
}

/* Small section labels / eyebrow text */
.eyebrow,
.section-label {
    font-size: 14px !important;
    letter-spacing: 2px !important;
    font-weight: 700 !important;
}

/* Upload section and file uploader */
[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] small {
    font-size: 16px !important;
}

/* Buttons */
.stButton button {
    font-size: 17px !important;
    font-weight: 700 !important;
    padding: 12px 24px !important;
    min-height: 48px !important;
}

/* Captions */
.stCaptionContainer,
.stCaptionContainer p {
    font-size: 14px !important;
}

/* Metrics and prediction results */
[data-testid="stMetricLabel"] {
    font-size: 16px !important;
}

[data-testid="stMetricValue"] {
    font-size: 36px !important;
    font-weight: 800 !important;
}

/* Make the interface more comfortable to read */
[data-testid="stAlert"] p {
    font-size: 17px !important;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. LOAD AI MODEL & CLASS NAMES
# =========================================================

@st.cache_resource
def load_model():
    return tf.keras.models.load_model("final_mobilenetv2.keras")

@st.cache_data
def load_class_names():
    with open("class_names.json", "r") as file:
        return json.load(file)

try:
    model = load_model()
    class_names = load_class_names()
except Exception as e:
    st.error(f"Unable to load the AI model or class names: {e}")
    st.stop()

# =========================================================
# 4. WASTE MANAGEMENT RECOMMENDATIONS
# =========================================================

recommendations = {
    "Glass": (
        "Glass can often be recycled into new glass products. "
        "Separate bottles and jars from general waste, rinse them if possible, "
        "and place them in a designated glass recycling collection point. "
        "Handle broken glass carefully and wrap sharp pieces before disposal."
    ),
    "Metal": (
        "Metal waste such as aluminium cans and steel containers can often be recycled. "
        "Empty and rinse containers, separate them from other waste, "
        "and send them to a metal recycling facility or collection point."
    ),
    "Organic": (
        "Organic waste such as fruit peels and vegetable scraps can be processed "
        "through composting. Separate it from non-organic waste and use a compost bin "
        "to turn suitable organic materials into nutrient-rich soil."
    ),
    "Other": (
        "This item may not fit the main recyclable categories. "
        "Check your local waste management guidelines before disposal. "
        "Separate hazardous or electronic components when applicable, "
        "and avoid mixing potentially recyclable materials with general waste."
    ),
    "Paper": (
        "Paper products can often be recycled when they are clean and dry. "
        "Remove non-paper materials such as plastic wrapping, flatten cardboard, "
        "and place the paper in a designated paper recycling collection point."
    ),
    "Plastic": (
        "Separate plastic waste from other materials. Check the recycling symbol "
        "and local collection guidelines, rinse containers when possible, "
        "and send accepted plastic items to an appropriate recycling facility."
    )
}

# =========================================================
# 5. BRAND IDENTITY & HEADER
# =========================================================

st.markdown("""
<div class="brand">
    <div class="brand-icon">♻</div>
    <div>
        <div class="brand-name">RE:SOURCE</div>
        <div class="brand-subtitle">INTELLIGENT WASTE TECHNOLOGY</div>
    </div>
</div>

<div class="hero">
    <div class="hero-label">01 / WASTE INTELLIGENCE</div>
    <h1>GIVE WASTE A<br>SECOND LIFE<span style="color:#B7F36B;">.</span></h1>
    <p>
        An intelligent waste classification system designed to identify
        materials, simplify waste separation, and encourage more
        responsible disposal.
    </p>
</div>
""", unsafe_allow_html=True)

# =========================================================
# 6. IMAGE UPLOAD
# =========================================================

st.markdown("""
<div class="section-label">02 / IMAGE ANALYSIS</div>
<div class="section-heading">UPLOAD YOUR WASTE</div>
<div class="section-description">
    Select a clear image of a waste item to begin AI-powered classification.
</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"],
    help="Supported formats: JPG, JPEG, PNG."
)

# =========================================================
# 7. CLASSIFICATION
# =========================================================

if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file)
        image = ImageOps.exif_transpose(image).convert("RGB")

        st.image(
            image,
            caption="UPLOADED WASTE IMAGE",
            use_container_width=True
        )

        st.markdown(
            '<div class="section-label">03 / AI CLASSIFICATION</div>',
            unsafe_allow_html=True
        )

        if st.button("CLASSIFY WASTE  →", use_container_width=True):

            with st.spinner("AI is analyzing your image..."):

                # Resize image to model input dimensions
                resized_image = image.resize((224, 224))

                # Convert to NumPy array.
                # MobileNetV2 preprocessing is already inside the model.
                image_array = np.array(resized_image).astype("float32")

                # Add batch dimension
                image_array = np.expand_dims(image_array, axis=0)

                # Run prediction
                predictions = model.predict(image_array, verbose=0)[0]

                predicted_index = int(np.argmax(predictions))
                predicted_class = class_names[predicted_index]
                confidence = float(predictions[predicted_index]) * 100

            # =================================================
            # 8. DISPLAY PREDICTION RESULTS
            # =================================================

            st.success("Classification completed successfully.")

            st.markdown(f"""
            <div class="result-card">
                <div class="result-tag">AI ANALYSIS / COMPLETE</div>
                <div class="confidence-caption">PREDICTED WASTE CATEGORY</div>
                <div class="result-category">{predicted_class.upper()}</div>
                <div class="confidence-caption">MODEL CONFIDENCE SCORE</div>
                <div class="confidence">{confidence:.2f}%</div>
            </div>
            """, unsafe_allow_html=True)

            # =================================================
            # 9. PREDICTION BREAKDOWN
            # =================================================

            st.markdown("""
            <div class="section-label">04 / MODEL OUTPUT</div>
            <div class="section-heading">PREDICTION BREAKDOWN</div>
            <div class="section-description">
                Probability distribution across all supported waste categories.
            </div>
            """, unsafe_allow_html=True)

            sorted_predictions = sorted(
                zip(class_names, predictions),
                key=lambda x: x[1],
                reverse=True
            )

            for category, score in sorted_predictions:
                percentage = float(score) * 100

                st.markdown(
                    f"**{category.upper()}** · {percentage:.2f}%"
                )
                st.progress(float(score))

            # =================================================
            # 10. RECOMMENDATION
            # =================================================

            recommendation = recommendations.get(
                predicted_class,
                "Please consult your local waste management guidelines."
            )

            st.markdown(f"""
            <div class="section-label">05 / SUSTAINABLE ACTION</div>
            <div class="section-heading">RECOMMENDED NEXT STEP</div>

            <div class="recommendation">
                <div class="recommendation-title">
                    HOW TO MANAGE {predicted_class.upper()} WASTE
                </div>
                <p class="recommendation-text">
                    {recommendation}
                </p>
            </div>
            """, unsafe_allow_html=True)

    except Exception as e:
        st.error(f"An error occurred while processing the image: {e}")

else:

    # =====================================================
    # EMPTY STATE
    # =====================================================

    st.markdown("""
    <div class="result-card" style="text-align:center; padding:35px 20px;">
        <div style="font-size:34px; margin-bottom:12px;">✳</div>
        <div style="color:#102A20; font-weight:800; font-size:17px;">
            READY TO IDENTIFY YOUR WASTE?
        </div>
        <p style="color:#758178; font-size:12px; line-height:1.7; margin-top:10px;">
            Upload an image to receive an AI classification,
            model confidence score, prediction breakdown,
            and practical waste management recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# 11. SUPPORTED CATEGORIES & FOOTER
# =========================================================

st.markdown("""
<div style="
    color:#758178;
    font-family:'DM Mono',monospace;
    font-size:9px;
    letter-spacing:1px;
    margin-top:20px;
">
SUPPORTED CATEGORIES / GLASS · METAL · ORGANIC · OTHER · PAPER · PLASTIC
</div>

<div class="footer">
    <span>RE:SOURCE — INTELLIGENT WASTE TECHNOLOGY</span>
    <span>POWERED BY MOBILENETV2</span>
</div>
""", unsafe_allow_html=True)
