import streamlit as st
import pickle

# Load trained model
model = pickle.load(open("notebooks\spam_model.pkl", "rb"))

st.set_page_config(page_title="Spam Email Detector", layout="centered")

st.title("📧 Spam Email Detection App")
st.write("Enter an email message below to check whether it is **Spam** or **Ham**.")

# Input text
email_text = st.text_area("✉️ Email Text", height=150) 

# Prediction
if st.button("Check Email"):
    if email_text.strip() == "":
        st.warning("Please enter some text.")
    else:
        prediction = model.predict([email_text])[0]

        if prediction == 1:
            st.error("🚨 This email is **SPAM**")
        else:
            st.success("✅ This email is **HAM (Not Spam)**")
