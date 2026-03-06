import streamlit as st
import nltk
from nltk.tokenize import word_tokenize
import nltk

nltk.download('punkt_tab')

nltk.download('punkt')

st.set_page_config(page_title="CareBot NLP", page_icon="🩺", layout="wide")

# Sidebar Navigation
page = st.sidebar.radio("Navigation", ["🏠 Home", "🩺 CareBot", "ℹ About"])

# ---------------- HOME PAGE ----------------
if page == "🏠 Home":

    st.title("🩺 CareBot with NLP")
    st.subheader("Smart Patient Support Assistant")

    st.write("""
    CareBot uses Natural Language Processing to understand
    user symptoms from sentences and provide health advice.
    """)

# ---------------- CAREBOT PAGE ----------------
elif page == "🩺 CareBot":

    st.title("🩺 CareBot Assistant (NLP Enabled)")

    medical_data = {

        "fever": {
            "advice": "High body temperature caused by infection.",
            "prevention": ["Drink water", "Take rest", "Maintain hygiene"],
            "emergency": ["Temperature above 103°F", "Fever lasting more than 3 days"]
        },

        "cold": {
            "advice": "Viral infection causing sneezing and runny nose.",
            "prevention": ["Wash hands", "Eat vitamin C foods"],
            "emergency": ["Breathing difficulty", "High fever"]
        },

        "headache": {
            "advice": "Pain in the head due to stress or dehydration.",
            "prevention": ["Drink water", "Sleep properly"],
            "emergency": ["Sudden severe headache", "Vision problems"]
        },

        "cough": {
            "advice": "Irritation in throat causing coughing.",
            "prevention": ["Avoid smoke", "Drink warm liquids"],
            "emergency": ["Cough lasting more than 2 weeks", "Breathing problems"]
        }
    }

    user_input = st.text_input("Describe your symptoms:")

    if st.button("Analyze Symptoms"):

        tokens = word_tokenize(user_input.lower())

        found = False

        for symptom in medical_data:

            if symptom in tokens:

                data = medical_data[symptom]

                st.success(f"Detected Symptom: {symptom}")

                st.subheader("🩺 Advice")
                st.write(data["advice"])

                st.subheader("🛡 Prevention Tips")
                for tip in data["prevention"]:
                    st.write("✔", tip)

                st.subheader("🚑 Emergency Warning Signs")
                for sign in data["emergency"]:
                    st.write("⚠", sign)

                found = True

        if not found:
            st.warning("Symptom not recognized. Please consult a doctor.")

# ---------------- ABOUT PAGE ----------------
elif page == "ℹ About":

    st.title("About CareBot NLP")

    st.write("""
    CareBot NLP is a healthcare assistant that uses:

    - Python
    - Streamlit
    - Natural Language Processing
    - NLTK
    """)

    st.warning("This system provides basic health information only.")
