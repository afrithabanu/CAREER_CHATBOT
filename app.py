import streamlit as st
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.title("🎓 Career Guidance Chatbot!!!")

st.write("Enter your interests, skills or academic background.")

user_input = st.text_area("Your Interests:")

if st.button("Suggest Career"):
    if user_input.strip() != "":
        vector = vectorizer.transform([user_input])
        prediction = model.predict(vector)
        probability = model.predict_proba(vector)

        confidence = max(probability[0]) * 100

        st.success(f"Suggested Career: {prediction[0]}")
        st.info(f"Confidence: {confidence:.2f}%")
    else:
        st.warning("Please enter something.")