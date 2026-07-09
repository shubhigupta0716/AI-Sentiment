import streamlit as st
import requests
st.set_page_config(
    page_title="Shubhi's AI Studio",
    page_icon="✨",
    layout="centered"
)
st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#dbeafe,#f5d0fe);
}

</style>
""", unsafe_allow_html=True)
st.sidebar.title("Navigation")

st.sidebar.write("Day 23")

st.sidebar.success("Streamlit UI")

st.title("Shubhi's AI")

st.progress(100)

st.caption("Ready to analyze text")


st.write(
    "Welcome to your AI Sentiment Analyzer!"
)

st.write(
    "Welcome to your AI Sentiment Analyzer!"
)

review = st.text_area(
    "Enter your review:",
    height=200
)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    analyze = st.button(
        "Analyze Sentiment",
        use_container_width=True
    )

if analyze:

    if review.strip() == "":
        st.warning("Please enter some text.")

    else:

        with st.spinner("Analyzing..."):

            response = requests.post(
                "http://127.0.0.1:8000/predict",
                json={"text": review}
            )

        data = response.json()

        sentiment = data["prediction"]
        confidence = data["confidence"]

        if sentiment == "POSITIVE":

            st.success(
                f"Sentiment: {sentiment}\n\nConfidence: {confidence*100:.2f}%"
            )

            st.balloons()

        else:

            st.error(
                f"Sentiment: {sentiment}\n\nConfidence: {confidence*100:.2f}%"
            )